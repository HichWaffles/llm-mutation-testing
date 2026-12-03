import pytest
from tqdm._tqdm import tqdm, TqdmDeprecationWarning, TqdmKeyError
import sys

def test_init_with_dynamic_ncols_none():
    tqdm_obj = tqdm(dynamic_ncols=None)
    assert tqdm_obj.dynamic_ncols is None

def test_init_with_smoothing_none():
    tqdm_obj = tqdm(smoothing=None)
    assert tqdm_obj.smoothing == 0





