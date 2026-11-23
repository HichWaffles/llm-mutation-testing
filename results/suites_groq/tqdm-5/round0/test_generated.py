import sys
import pytest
from hypothesis import given, strategies as st

# Import the module and the class under test
import tqdm._tqdm as tqdm_mod
from tqdm._tqdm import tqdm, TqdmKeyError, TqdmDeprecationWarning


# ----------------------------------------------------------------------
# Helper objects
# ----------------------------------------------------------------------
class DummyFile:
    """A minimal file‑like object that records writes and can pretend to be a TTY."""
    def __init__(self, isatty: bool = True):
        self._isatty = isatty
        self.written = []

    def write(self, s):
        self.written.append(s)

    def flush(self):
        pass

    def isatty(self):
        return self._isatty


# ----------------------------------------------------------------------
# Fixtures
# ----------------------------------------------------------------------
@pytest.fixture(autouse=True)
def clean_instances():
    """Ensure the class‑level instance registry is empty before and after each test."""
    # tqdm._tqdm.tqdm._instances is a list used internally; clear it if present.
    if hasattr(tqdm_mod.tqdm, "_instances"):
        tqdm_mod.tqdm._instances.clear()
    yield
    if hasattr(tqdm_mod.tqdm, "_instances"):
        tqdm_mod.tqdm._instances.clear()


# ----------------------------------------------------------------------
# Tests
# ----------------------------------------------------------------------
def test_default_initialisation(monkeypatch):
    """Basic construction with an iterable – total should be derived, ascii defaults to unicode support."""
    dummy = DummyFile()
    # Force unicode support to be reported as True → ascii becomes False
    monkeypatch.setattr(tqdm_mod, "_supports_unicode", lambda f: True)

    t = tqdm(iterable=[1, 2, 3], file=dummy)

    assert t.iterable == [1, 2, 3]
    assert t.total == 3
    assert t.desc == ""
    assert t.ascii is False
    assert isinstance(t.pos, int)
    assert t.n == 0
    # The status printer writes at least one line on construction
    assert dummy.written, "expected progress bar output on init"


def test_disable_true_early_return(monkeypatch):
    """When disable=True the constructor returns early – no output is produced."""
    dummy = DummyFile()
    t = tqdm(iterable=[1, 2], disable=True, file=dummy)

    assert t.disable is True
    assert t.iterable == [1, 2]
    assert t.n == 0
    # No writes because the early‑return path skips the printer
    assert dummy.written == []


def test_disable_none_non_tty(monkeypatch):
    """disable=None with a non‑tty file should auto‑disable."""
    dummy = DummyFile(isatty=False)
    t = tqdm(iterable=[42], disable=None, file=dummy)

    assert t.disable is True
    assert t.iterable == [42]
    # Still no output because the bar is disabled
    assert dummy.written == []


def test_unknown_kwargs_raises(monkeypatch):
    """Passing an unexpected keyword should raise TqdmKeyError."""
    dummy = DummyFile()
    with pytest.raises(TqdmKeyError) as exc:
        tqdm(iterable=[1], foo="bar", file=dummy)
    assert "Unknown argument(s)" in str(exc.value)


def test_nested_deprecation_warning(monkeypatch):
    """The deprecated 'nested' keyword should raise TqdmDeprecationWarning."""
    dummy = DummyFile()
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(iterable=[1], nested=True, file=dummy)


def test_bar_format_unicode_conversion(monkeypatch):
    """When ascii=False and a bar_format is supplied it should be passed through _unicode."""
    dummy = DummyFile()
    monkeypatch.setattr(tqdm_mod, "_supports_unicode", lambda f: True)
    monkeypatch.setattr(tqdm_mod, "_unicode", lambda s: "UNICODE")
    t = tqdm(iterable=[1], ascii=False, bar_format="abc", file=dummy)

    assert t.bar_format == "UNICODE"


def test_ascii_explicit_overrides_unicode_detection(monkeypatch):
    """Explicit ascii=True should stay True even if unicode is supported."""
    dummy = DummyFile()
    monkeypatch.setattr(tqdm_mod, "_supports_unicode", lambda f: True)
    t = tqdm(iterable=[1], ascii=True, file=dummy)

    assert t.ascii is True


def test_postfix_non_dict_is_stored_directly(monkeypatch):
    """A non‑mapping postfix should be stored unchanged."""
    dummy = DummyFile()
    t = tqdm(iterable=[1], postfix="xyz", file=dummy)

    assert t.postfix == "xyz"


def test_miniters_default_and_dynamic_flag(monkeypatch):
    """When miniters is omitted it defaults to 0 and dynamic_miniters becomes True."""
    dummy = DummyFile()
    t = tqdm(iterable=[1, 2, 3], file=dummy)

    assert t.miniters == 0
    assert t.dynamic_miniters is True


def test_ascii_default_when_unicode_not_supported(monkeypatch):
    """If the output stream does not support unicode, ascii defaults to True."""
    dummy = DummyFile()
    monkeypatch.setattr(tqdm_mod, "_supports_unicode", lambda f: False)
    t = tqdm(iterable=[1], file=dummy)

    assert t.ascii is True


@given(st.lists(st.integers()))
def test_total_is_len_of_iterable(lst):
    """Property: when total is omitted, it should equal len(iterable)."""
    dummy = DummyFile()
    t = tqdm(iterable=lst, file=dummy)
    assert t.total == len(lst)


def test_total_none_when_iterable_has_no_len(monkeypatch):
    """If iterable has no __len__, total stays None."""
    class NoLen:
        def __iter__(self):
            return iter([1, 2, 3])

    dummy = DummyFile()
    t = tqdm(iterable=NoLen(), file=dummy)
    assert t.total is None
