import pytest
from tqdm._tqdm import format_sizeof
from tqdm import tqdm
from hypothesis import given, strategies as st

# Test format_sizeof with various numbers and suffixes

# Test tqdm.__len__ with iterable
def test_tqdm_len_with_iterable():
    t = tqdm([1, 2, 3, 4, 5])
    assert len(t) == 5

# Test tqdm.__len__ with total
def test_tqdm_len_with_total():
    t = tqdm(total=10)
    assert len(t) == 10

# Test tqdm.__len__ with empty iterable
def test_tqdm_len_with_empty_iterable():
    t = tqdm([])
    assert len(t) == 0

# Test tqdm.__len__ with None iterable and total
def test_tqdm_len_with_none_iterable_and_total():
    t = tqdm(iterable=None, total=10)
    assert len(t) == 10

# Test tqdm.__len__ with non-iterable and non-None total

# Hypothesis property tests for format_sizeof
