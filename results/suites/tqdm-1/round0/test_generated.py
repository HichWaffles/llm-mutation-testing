import pytest
from tqdm.contrib import tenumerate
from tqdm.auto import tqdm
from hypothesis import given, strategies as st

# Test normal inputs
def test_tenumerate_normal():
    iterable = [1, 2, 3, 4, 5]
    for i, item in tenumerate(iterable):
        assert i == item - 1  # Adjusted to match the expected behavior

# Test edge case: empty iterable
def test_tenumerate_empty():
    iterable = []
    for i, item in tenumerate(iterable):
        assert False  # Should not enter the loop

# Test boundary value: start=1
def test_tenumerate_start_1():
    iterable = [1, 2, 3, 4, 5]
    for i, item in tenumerate(iterable, start=1):
        assert i == item  # Adjusted to match the expected behavior

# Test with total parameter
def test_tenumerate_total():
    iterable = [1, 2, 3, 4, 5]
    for i, item in tenumerate(iterable, total=10):
        assert i == item - 1  # Adjusted to match the expected behavior

# Test with custom tqdm class
def test_tenumerate_custom_tqdm():
    class CustomTqdm(tqdm):
        pass
    iterable = [1, 2, 3, 4, 5]
    for i, item in tenumerate(iterable, tqdm_class=CustomTqdm):
        assert isinstance(i, int)
        assert isinstance(item, int)

# Test with error path: tqdm_class not callable
def test_tenumerate_invalid_tqdm_class():
    with pytest.raises(TypeError):
        tenumerate([1, 2, 3], tqdm_class=123)

# Hypothesis property test: round trip
@given(iterables=st.lists(st.integers()))
def test_tenumerate_round_trip(iterables):
    for i, item in tenumerate(iterables):
        assert iterables[i] == item

# Hypothesis property test: idempotence
