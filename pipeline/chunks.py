"""Long target functions (over generate.MAX_TARGET_LINES) are tested in parts, one request per part.

A 7B model with an 8k-token window can't read a 200-line function, its helpers and a test file at once and still
write a full answer. So each long function is cut into parts of about CHUNK_LINES lines at statement boundaries
(descending into a big if/for/try when one statement is itself too long). Each request shows:
  - the whole function with the part marked, when that fits the token budget, otherwise
  - an outline: the signature, the if/for/try/else lines that lead to the part, and the part in full.
Each part's tests go to their own file (test_generated_p<k>.py); the suite is the folder, as in the rounds.

In the strengthening rounds every surviving mutant and every uncovered line is sent with the part it sits in.
"""
from __future__ import annotations

import ast
import re
import warnings
from dataclasses import asdict, dataclass
from pathlib import Path

import llm
from targets import Target

CHUNK_LINES = 60          # lines per part
MIN_PART = 15             # a smaller leftover joins its neighbour
GEN_BUDGET = 4000         # tokens of code context in a generation request (window 8192, answer up to 3000)
STRENGTHEN_BUDGET = 2000  # tokens of code context in a strengthening request; the mutants need the rest
WINDOW = 8192
ANSWER = 3000
SYSTEM_TOKENS = 600       # system prompt + instructions, rounded up


@dataclass
class Part:
    file: str
    module: str
    qualname: str
    start: int            # file line numbers, inclusive
    end: int
    index: int            # 1-based, across all targets of the bug
    of: int
    whole: bool           # the part is the whole function (short targets of a bug that also has a long one)

    def label(self) -> str:
        return f"part {self.index} of {self.of}: `{self.qualname}` lines {self.start}-{self.end}"


def _parse(path: Path) -> tuple[list[str], ast.Module]:
    src = path.read_text(errors="replace")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", SyntaxWarning)
        return src.splitlines(), ast.parse(src)


def _start(node) -> int:
    return min([node.lineno] + [d.lineno for d in getattr(node, "decorator_list", [])])


def func_node(tree: ast.Module, t: Target):
    for n in ast.walk(tree):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and _start(n) == t.lineno and n.end_lineno == t.end_lineno:
            return n
    raise LookupError(f"{t.qualname} not found at lines {t.lineno}-{t.end_lineno}")


def _kids(node) -> list:
    """Child statements of a compound statement (if/for/while/with/try) or an except clause."""
    if not isinstance(node, (ast.stmt, ast.ExceptHandler)):
        return []                                   # an expression (x if c else y, lambda) has no statements
    out = []
    for field in ("body", "handlers", "orelse", "finalbody"):
        seq = getattr(node, field, None)
        if isinstance(seq, list):
            out += [k for k in seq if hasattr(k, "lineno")]
    return sorted(out, key=lambda k: k.lineno)


def _split(stmts: list, limit: int) -> list[tuple[int, int]]:
    """Greedy runs of consecutive statements up to `limit` lines; a statement longer than that is split inside."""
    out, cur = [], None
    for s in stmts:
        a, b = _start(s), s.end_lineno
        if b - a + 1 > limit and _kids(s):
            if cur:
                out.append(cur)
                cur = None
            subs = _split(_kids(s), limit)
            subs[0] = (a, subs[0][1])                 # the `if ...:` / `try:` header goes with its first part
            out += subs
            continue
        if cur and b - cur[0] + 1 > limit:
            out.append(cur)
            cur = (a, b)
        else:
            cur = (cur[0], b) if cur else (a, b)
    if cur:
        out.append(cur)
    return out


def split_function(fn, t: Target, limit: int = CHUNK_LINES) -> list[tuple[int, int]]:
    """Contiguous ranges covering the whole function, each about `limit` lines."""
    ranges = sorted(_split(fn.body, limit))
    if not ranges:
        return [(t.lineno, t.end_lineno)]
    # Make them contiguous: lines between two parts (an `else:`, a blank line) go with the part after them.
    fixed, prev_end = [], t.lineno - 1
    for a, b in ranges:
        fixed.append([prev_end + 1, max(b, prev_end + 1)])
        prev_end = fixed[-1][1]
    fixed[-1][1] = t.end_lineno
    # Fold leftovers that are too small into a neighbour.
    i = 0
    while len(fixed) > 1 and i < len(fixed):
        a, b = fixed[i]
        if b - a + 1 < MIN_PART:
            j = i - 1 if i > 0 else i + 1
            lo, hi = min(i, j), max(i, j)
            fixed[lo] = [fixed[lo][0], fixed[hi][1]]
            del fixed[hi]
            i = 0
            continue
        i += 1
    return [(a, b) for a, b in fixed]


def plan(root: Path, targets: list[Target], max_lines: int) -> list[Part]:
    """Parts for a bug whose targets add up to more than `max_lines`: long functions are split, short ones are
    one part each."""
    raw = []
    for t in targets:
        size = t.end_lineno - t.lineno + 1
        if size <= CHUNK_LINES + MIN_PART:
            raw.append((t, t.lineno, t.end_lineno, True))
            continue
        _, tree = _parse(root / t.file)
        for a, b in split_function(func_node(tree, t), t):
            raw.append((t, a, b, False))
    return [Part(t.file, t.module, t.qualname, a, b, i, len(raw), whole) for i, (t, a, b, whole) in enumerate(raw, 1)]


def parts_to_json(parts: list[Part]) -> list[dict]:
    return [asdict(p) for p in parts]


def parts_from_json(rows: list[dict]) -> list[Part]:
    return [Part(**r) for r in rows]


# ---------------------------------------------------------------- what one request shows

def _class_prefix(lines: list[str], tree: ast.Module, t: Target) -> str:
    """For a method: the class line and the __init__ signature, as prompts.context_for shows them."""
    if "." not in t.qualname:
        return ""
    cls_name = t.qualname.split(".")[0]
    cls = next((n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == cls_name), None)
    if cls is None:
        return ""
    init = next((n for n in cls.body if isinstance(n, ast.FunctionDef) and n.name == "__init__"), None)
    sig = ""
    if init and f"{cls_name}.__init__" != t.qualname:
        sig = "\n    # __init__ signature (body omitted):\n" + "\n".join(lines[init.lineno - 1:init.body[0].lineno - 1])
    return f"{lines[cls.lineno - 1]}{sig}\n    ...\n"


def _outline_lines(fn, lines: list[str], t: Target, a: int, b: int) -> set[int]:
    """Line numbers to keep in an outline of `fn` around the part a..b."""
    keep = set(range(t.lineno, fn.body[0].lineno))                     # decorators and the def line(s)
    doc = fn.body[0]
    if isinstance(doc, ast.Expr) and isinstance(getattr(doc, "value", None), ast.Constant) \
            and isinstance(doc.value.value, str) and doc.end_lineno - doc.lineno < 8:
        keep |= set(range(doc.lineno, doc.end_lineno + 1))
    keep |= set(range(a, b + 1))
    for node in ast.walk(fn):
        kids = _kids(node)
        if node is fn or not kids or not (_start(node) < a <= node.end_lineno):
            continue
        keep |= set(range(_start(node), kids[0].lineno))               # the header: `if x:`, `for ...:`, `except E:`
        for field in ("orelse", "finalbody"):                          # `else:` / `finally:` on the way to the part
            seq = getattr(node, field, None) or []
            if seq and seq[0].lineno <= a:
                for n in range(seq[0].lineno - 1, _start(node), -1):
                    if re.match(r"\s*(else|finally)\s*:", lines[n - 1]):
                        keep.add(n)
                        break
    return keep


def _render(lines: list[str], t: Target, keep: set[int] | None, part: Part, mark: bool) -> str:
    out, skipped = [], []

    def flush():
        if skipped:
            ind = re.match(r"\s*", lines[skipped[0] - 1]).group(0)
            out.append(f"{ind}# ... {len(skipped)} lines not shown ...")
            skipped.clear()

    for n in range(t.lineno, t.end_lineno + 1):
        if keep is not None and n not in keep:
            skipped.append(n)
            continue
        flush()
        if mark and n == part.start:
            ind = re.match(r"\s*", lines[n - 1]).group(0)
            out.append(f"{ind}# >>> PART {part.index} STARTS HERE (line {part.start})")
        out.append(lines[n - 1])
        if mark and n == part.end:
            ind = re.match(r"\s*", lines[part.start - 1]).group(0)
            out.append(f"{ind}# <<< PART {part.index} ENDS HERE (line {part.end})")
    flush()
    return "\n".join(out)


def _helpers(lines: list[str], tree: ast.Module, t: Target, fn, max_lines: int) -> str:
    """Module-level defs and constants the function uses (same rule as prompts.context_for)."""
    used = {n.id for n in ast.walk(fn) if isinstance(n, ast.Name)}
    own = t.qualname.split(".")[0]
    out, budget = [], max_lines
    for node in tree.body:
        name = None
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            name = node.name
        elif isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id
        if not name or name not in used or name == own:
            continue
        seg = "\n".join(lines[node.lineno - 1:node.end_lineno])
        if isinstance(node, ast.ClassDef) and seg.count("\n") > 40:
            seg = lines[node.lineno - 1] + "\n    ...  # class body omitted"
        n = seg.count("\n") + 1
        if n > budget:
            continue
        budget -= n
        out.append(seg)
    return "\n\n".join(out)


def tokens(text: str) -> int:
    return llm.estimate_tokens([{"content": text}])


def context(root: Path, part: Part, targets: list[Target], budget: int, python: str | None = None) -> str:
    """The richest view of the part's function that fits `budget` tokens:
    whole function + helpers -> whole function + fewer helpers -> whole function -> outline + helpers -> outline."""
    t = next(x for x in targets if x.file == part.file and x.qualname == part.qualname)
    lines, tree = _parse(root / part.file)
    fn = func_node(tree, t)
    head = (f"The tests run on Python {python}.\n\n" if python else "") + f"## Module `{t.module}` (file {t.file})\n"
    prefix = _class_prefix(lines, tree, t)
    title = f"### Target: `{t.qualname}`" + (f" (method of class `{t.qualname.split('.')[0]}`)" if prefix else "")
    if not part.whole:
        title += f", {t.end_lineno - t.lineno + 1} lines long; this request is about part {part.index} (lines {part.start}-{part.end})"
    full_keep, outline_keep = None, _outline_lines(fn, lines, t, part.start, part.end)
    variants = [(full_keep, 400), (full_keep, 120), (full_keep, 0), (outline_keep, 120), (outline_keep, 0)]
    text = ""
    for keep, helper_lines in variants:
        body = _render(lines, t, keep, part, mark=not part.whole)
        helpers = _helpers(lines, tree, t, fn, helper_lines) if helper_lines else ""
        text = (f"{head}{title}\n```python\n{prefix}{body}\n```\n"
                + (f"### Helpers and constants it uses (for context, not the focus)\n```python\n{helpers}\n```\n" if helpers else ""))
        if keep is not None and keep is outline_keep:
            text = text.replace("```python\n", "```python\n# Outline: the rest of the function is left out; "
                                               "the lines shown lead to the part to test.\n", 1)
        if tokens(text) <= budget:
            break
    return text


def repair_budget(code: str, failures: str) -> int:
    """What is left for code context in a repair request: the test file goes in and comes back out."""
    # the answer is about as long as the file, and the model call wants at least 1,500 tokens of room for it
    # (reserving only "2 * code" left youtube-dl-2 a 6,888-token repair the model call refused)
    c = tokens(code)
    return WINDOW - 200 - SYSTEM_TOKENS - tokens(failures) - c - max(c, 1500)


def generate_prompt(part: Part, ctx: str, done_tests: list[str]) -> str:
    if part.whole:
        ask = f"Write a pytest test file for `{part.module}.{part.qualname}`."
    else:
        ask = (f"`{part.module}.{part.qualname}` is too long to test in one go, so its tests are written in parts. "
               f"This request is {part.label()}, marked with `# >>>` and `# <<<` below. Write tests whose inputs make the "
               "function run that part, and assert exact results that depend on what that part does. Other parts are "
               "covered by other requests.")
    have = ("\n\nTests already written for other parts (don't repeat them): " + ", ".join(done_tests[:80])) if done_tests else ""
    return f"{ask}\n\n{ctx}{have}\nReturn the complete test file in one ```python block."


# ---------------------------------------------------------------- strengthening: which part a mutant or gap is in

def part_of_line(parts: list[Part], file: str, line: int) -> Part | None:
    return next((p for p in parts if p.file == file and p.start <= line <= p.end), None)


def part_of_survivor(parts: list[Part], root: Path, s: dict) -> Part:
    """By line number when the tool gave one, else by finding the removed source line inside the parts."""
    if s.get("line") and s.get("file"):
        p = part_of_line(parts, s["file"], s["line"])
        if p:
            return p
    fn = s.get("function") or ""
    named = [p for p in parts if p.qualname.split(".")[-1] in fn] or parts      # mutmut: "x_format_meter__mutmut_26"
    old = [l[1:].strip() for l in s.get("diff", "").splitlines() if l.startswith("-") and not l.startswith("---")]
    old = [o for o in old if o]
    cache: dict[str, list[str]] = {}
    for p in named if old else []:
        src = cache.setdefault(p.file, (root / p.file).read_text(errors="replace").splitlines())
        if any(o in {x.strip() for x in src[p.start - 1:p.end]} for o in old):
            return p
    return named[0]
