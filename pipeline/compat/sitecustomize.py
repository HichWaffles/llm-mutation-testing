"""Loaded automatically by Python when this folder is on PYTHONPATH.

Shims for standard-library names that old BugsInPy code/tests use but modern Python removed.
Each shim restores the old *observable* behaviour; none touches project code.
"""
import sys

# Removed in 3.9. Had no effect since the 3.2 GIL rewrite; old tqdm tests call it in setup.
if not hasattr(sys, "setcheckinterval"):
    sys.setcheckinterval = lambda interval: None
    sys.getcheckinterval = lambda: 100
