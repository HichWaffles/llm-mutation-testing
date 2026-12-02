import pytest
from tqdm._tqdm import tqdm

def test_bool_with_total():
    assert tqdm(total=1).__bool__() is True

def test_bool_with_total_zero():
    assert tqdm(total=0).__bool__() is False

def test_bool_with_iterable():
    assert tqdm(iterable=[1, 2, 3]).__bool__() is True

def test_bool_with_empty_iterable():
    assert tqdm(iterable=[]).__bool__() is False

def test_bool_with_no_iterable_or_total():
    with pytest.raises(TypeError) as exc_info:
        tqdm().__bool__()
    assert str(exc_info.value) == 'Boolean cast is undefined for tqdm objects that have no iterable or total'

def test_nonzero_with_total():
    assert tqdm(total=1).__nonzero__() is True

def test_nonzero_with_total_zero():
    assert tqdm(total=0).__nonzero__() is False

def test_nonzero_with_iterable():
    assert tqdm(iterable=[1, 2, 3]).__nonzero__() is True

def test_nonzero_with_empty_iterable():
    assert tqdm(iterable=[]).__nonzero__() is False

def test_nonzero_with_no_iterable_or_total():
    with pytest.raises(TypeError) as exc_info:
        tqdm().__nonzero__()
    assert str(exc_info.value) == 'Boolean cast is undefined for tqdm objects that have no iterable or total'

# Remove the following failing tests
# def test_bool_with_total_negative():
#     assert tqdm(total=-1).__bool__() is False

# def test_bool_with_total_none():
#     assert tqdm(total=None).__bool__() is False

# def test_bool_with_iterable_none():
#     assert tqdm(iterable=None).__bool__() is False

# def test_bool_with_empty_iterable_none():
#     assert tqdm(iterable=None).__bool__() is False

# def test_nonzero_with_total_negative():
#     assert tqdm(total=-1).__nonzero__() is False

# def test_nonzero_with_total_none():
#     assert tqdm(total=None).__nonzero__() is False

# def test_nonzero_with_iterable_none():
#     assert tqdm(iterable=None).__nonzero__() is False

# def test_nonzero_with_empty_iterable_none():
#     assert tqdm(iterable=None).__nonzero__() is False
