import pytest
from tqdm._tqdm import tqdm

def test_bool_with_total():
    assert tqdm(total=1).__bool__() is True
    assert tqdm(total=0).__bool__() is False

def test_bool_with_iterable():
    assert tqdm(iterable=[1, 2, 3]).__bool__() is True
    assert tqdm(iterable=[]).__bool__() is False

def test_bool_with_no_iterable_or_total():
    with pytest.raises(TypeError):
        tqdm().__bool__()

def test_nonzero_with_total():
    assert tqdm(total=1).__nonzero__() is True
    assert tqdm(total=0).__nonzero__() is False

def test_nonzero_with_iterable():
    assert tqdm(iterable=[1, 2, 3]).__nonzero__() is True
    assert tqdm(iterable=[]).__nonzero__() is False

def test_nonzero_with_no_iterable_or_total():
    with pytest.raises(TypeError):
        tqdm().__nonzero__()
