import pytest
from tqdm._tqdm import tqdm

def test_tqdm_bool_total_not_none_and_positive():
    # total is 5, iterable is None
    t = tqdm(total=5)
    assert t.__bool__() is True

def test_tqdm_bool_total_not_none_zero():
    # total is 0, iterable is None
    t = tqdm(total=0)
    assert t.__bool__() is False

def test_tqdm_bool_total_not_none_negative():
    # total is -1, iterable is None
    t = tqdm(total=-1)
    assert t.__bool__() is False

def test_tqdm_bool_total_not_none_but_iterable_present():
    # total is 1, iterable is [1,2]
    t = tqdm(total=1, iterable=[1,2])
    assert t.__bool__() is True

def test_tqdm_bool_total_not_none_but_iterable_empty():
    # total is 1, iterable is empty list
    t = tqdm(total=1, iterable=[])
    assert t.__bool__() is True

def test_tqdm_bool_total_is_none_and_iterable_exists_truthy():
    # total is None, iterable is [1,2]
    t = tqdm(iterable=[1,2])
    assert t.__bool__() is True

def test_tqdm_bool_total_is_none_and_iterable_exists_falsy():
    # total is None, iterable is empty list
    t = tqdm(iterable=[])
    assert t.__bool__() is False

def test_tqdm_bool_total_is_none_and_iterable_isNone():
    # total is None, iterable is None
    t = tqdm(iterable=None, total=None)
    with pytest.raises(TypeError) as exc:
        t.__bool__()
    assert str(exc.value) == "Boolean cast is undefined for tqdm objects that have no iterable or total"
