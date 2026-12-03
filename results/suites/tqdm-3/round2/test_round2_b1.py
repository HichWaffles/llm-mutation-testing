import pytest
from tqdm._tqdm import tqdm

def test_tqdm_bool_with_total():
    assert tqdm(total=1).__bool__() is True

def test_tqdm_bool_with_iterable():
    assert tqdm(iterable=[1, 2, 3]).__bool__() is True

def test_tqdm_bool_no_iterable_or_total():
    with pytest.raises(TypeError):
        tqdm().__bool__()

def test_tqdm_nonzero_with_total():
    assert tqdm(total=1).__nonzero__() is True

def test_tqdm_nonzero_with_iterable():
    assert tqdm(iterable=[1, 2, 3]).__nonzero__() is True

def test_tqdm_nonzero_no_iterable_or_total():
    with pytest.raises(TypeError):
        tqdm().__nonzero__()
