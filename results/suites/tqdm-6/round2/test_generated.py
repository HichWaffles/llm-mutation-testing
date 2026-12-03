import pytest
from tqdm._tqdm import tqdm

def test_len_with_total():
    tqdm_obj = tqdm(total=100)
    assert tqdm_obj.__len__() == 100

def test_len_with_iterable():
    tqdm_obj = tqdm(iterable=range(100))
    assert tqdm_obj.__len__() == 100

def test_len_with_iterable_shape():
    tqdm_obj = tqdm(iterable=[1, 2, 3])
    assert tqdm_obj.__len__() == 3

def test_len_with_no_iterable_or_total():
    tqdm_obj = tqdm()
    assert tqdm_obj.__len__() is None

def test_len_with_none_iterable():
    tqdm_obj = tqdm(iterable=None)
    assert tqdm_obj.__len__() is None

def test_len_with_non_iterable_no_total():
    tqdm_obj = tqdm(iterable=object())
    assert tqdm_obj.__len__() is None

def test_len_with_non_iterable_with_total():
    tqdm_obj = tqdm(iterable=object(), total=100)
    assert tqdm_obj.__len__() == 100

def test_len_with_empty_iterable():
    tqdm_obj = tqdm(iterable=[])
    assert tqdm_obj.__len__() == 0

def test_len_with_iterable_with_total():
    tqdm_obj = tqdm(iterable=range(50), total=100)
    assert tqdm_obj.__len__() == 50

def test_len_with_iterable_with_total_and_shape():
    tqdm_obj = tqdm(iterable=[1, 2, 3], total=100)
    assert tqdm_obj.__len__() == 3
