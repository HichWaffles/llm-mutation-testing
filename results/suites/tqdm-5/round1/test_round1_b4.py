import pytest
from tqdm._tqdm import tqdm, TqdmDeprecationWarning, TqdmKeyError
import sys




def test_init_with_ncols_none():
    tqdm_obj = tqdm(iterable=[], ncols=None)
    assert tqdm_obj.ncols is None

def test_init_with_mininterval_none():
    tqdm_obj = tqdm(iterable=[], mininterval=None)
    assert tqdm_obj.mininterval == 0

def test_init_with_maxinterval_none():
    tqdm_obj = tqdm(iterable=[], maxinterval=None)
    assert tqdm_obj.maxinterval == 0

def test_init_with_ascii_none():
    tqdm_obj = tqdm(iterable=[], ascii=None)
    assert tqdm_obj.ascii is False

def test_init_with_disable_true():
    tqdm_obj = tqdm(iterable=[], disable=True)
    assert tqdm_obj.disable


# EQUIVALENT: M20: total is not changed by the mutation

# EQUIVALENT: M21: iterable is not changed by the mutation
def test_init_with_none_iterable():
    tqdm_obj = tqdm(iterable=None)
    assert tqdm_obj.iterable is None

# EQUIVALENT: M22: pos is not changed by the mutation

# EQUIVALENT: M23: n is not changed by the mutation

# EQUIVALENT: M24: total is not changed by the mutation

# EQUIVALENT: M25: disable is not changed by the mutation
def test_init_with_none_disable():
    tqdm_obj = tqdm(iterable=[], disable=None)
    assert tqdm_obj.disable is True

# EQUIVALENT: M26: disable is not changed by the mutation
def test_init_with_false_disable():
    tqdm_obj = tqdm(iterable=[], disable=False)
    assert tqdm_obj.disable is False

# EQUIVALENT: M27: pos is not changed by the mutation

# EQUIVALENT: M28: _instances.remove is not changed by the mutation

# EQUIVALENT: M29: nested check is not changed by the mutation
def test_init_with_nested_in_kwargs():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(iterable=[], nested=True)
