import pytest
from tqdm.contrib import tenumerate
from tqdm.auto import tqdm
from hypothesis import given, strategies as st

@given(st.lists(st.integers()))
def test_tenumerate_no_numpy(iterable):
    result = tenumerate(iterable)
    assert isinstance(result, enumerate)
    assert list(result) == list(enumerate(iterable))

@given(st.lists(st.integers()))
def test_tenumerate_no_numpy_with_start(iterable):
    result = tenumerate(iterable, start=1)
    assert isinstance(result, enumerate)
    assert list(result) == list(enumerate(iterable, start=1))

@given(st.lists(st.integers()))
def test_tenumerate_no_numpy_with_total(iterable):
    result = tenumerate(iterable, total=10)
    assert isinstance(result, enumerate)
    assert list(result) == list(enumerate(iterable))

@given(st.lists(st.integers()))
def test_tenumerate_no_numpy_with_custom_tqdm(iterable):
    result = tenumerate(iterable, tqdm_class=tqdm)
    assert isinstance(result, enumerate)
    assert list(result) == list(enumerate(iterable))

@given(st.lists(st.integers()))
def test_tenumerate_no_numpy_with_invalid_tqdm_class(iterable):
    with pytest.raises(TypeError):
        tenumerate(iterable, tqdm_class=123)

@given(st.lists(st.integers()))
def test_tenumerate_no_numpy_with_total_none(iterable):
    result = tenumerate(iterable, total=None)
    assert isinstance(result, enumerate)
    assert list(result) == list(enumerate(iterable))

@given(st.lists(st.integers()))
def test_tenumerate_no_numpy_with_total_zero(iterable):
    result = tenumerate(iterable, total=0)
    assert isinstance(result, enumerate)
    assert list(result) == list(enumerate(iterable))


@given(st.lists(st.integers()))
def test_tenumerate_no_numpy_with_total_large(iterable):
    result = tenumerate(iterable, total=1000000)
    assert isinstance(result, enumerate)
    assert list(result) == list(enumerate(iterable))


@given(st.lists(st.integers()))
def test_tenumerate_no_numpy_with_total_large_positive(iterable):
    result = tenumerate(iterable, total=1000000)
    assert isinstance(result, enumerate)
    assert list(result) == list(enumerate(iterable))

@given(st.lists(st.integers()))
def test_tenumerate_no_numpy_with_total_large_zero(iterable):
    result = tenumerate(iterable, total=0)
    assert isinstance(result, enumerate)
    assert list(result) == list(enumerate(iterable))


@given(st.lists(st.integers()))
def test_tenumerate_no_numpy_with_total_large_positive_zero(iterable):
    result = tenumerate(iterable, total=0)
