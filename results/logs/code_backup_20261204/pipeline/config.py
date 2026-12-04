"""Paths and settings. Heavy work lives on the WSL ext4 disk (~/work), not on /mnt/c."""
from pathlib import Path

HOME = Path.home()
BUGSINPY = HOME / "work" / "BugsInPy"
WORK = HOME / "work" / "ltm"                 # repos, worktrees, venvs, mutation runs
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RESULTS = PROJECT_ROOT / "results"
UV = HOME / ".local" / "bin" / "uv"

PILOT_PROJECTS = ["youtube-dl", "tqdm"]

# Interpreters tried in order. Our tools (current mutmut, Cosmic Ray, Hypothesis)
# need a modern Python, so we never go below 3.10 even though BugsInPy lists 3.6/3.7.
PYTHONS = ["3.12", "3.10"]

# Packages every environment gets. Project code is put on PYTHONPATH, never installed.
BASE_PACKAGES = ["pytest", "coverage", "hypothesis", "mutmut", "cosmic-ray"]

# Extra packages a project's own tests import. Filled in from experiments, not guessed.
PROJECT_PACKAGES: dict[str, list[str]] = {
    # Optional dependencies the code under test imports (found by scanning the target modules'
    # imports, 2026-11-24). Python 2 fallbacks (urllib2, cookielib, ...) and msvcrt are not needed.
    "youtube-dl": ["xattr"],
    # Old tqdm tests import nose (with_setup, SkipTest, assert_raises, eq_). nose itself is broken on
    # Python >= 3.10; pynose is its maintained fork. pytest 8 dropped nose-style setup, hence < 8.
    "tqdm": ["pynose", "pytest<8", "numpy", "pandas", "matplotlib", "colorama"],
}

TEST_TIMEOUT_S = 600
