import pytest
from tqdm._tqdm import format_sizeof
from tqdm import tqdm
from hypothesis import given, strategies as st

# Test format_sizeof with various inputs




# Test format_sizeof with various mutants










# Test __len__ method of tqdm
def test_tqdm_len_with_iterable():
    t = tqdm([1, 2, 3])
    assert len(t) == 3

def test_tqdm_len_with_total():
    t = tqdm(total=5)
    assert len(t) == 5

def test_tqdm_len_with_empty_iterable():
    t = tqdm([])
    assert len(t) == 0

# Test __len__ method with various mutants
def test_tqdm_len_mutant_M1():
    t = tqdm([1, 2, 3], desc='XXXX')
    assert len(t) == 3



def test_tqdm_len_mutant_M4():
    t = tqdm([1, 2, 3], mininterval=0.1, miniters=None)
    assert len(t) == 3

def test_tqdm_len_mutant_M5():
    t = tqdm([1, 2, 3], ascii=None, disable=False)
    assert len(t) == 3

def test_tqdm_len_mutant_M6():
    t = tqdm([1, 2, 3], unit='it', unit_scale=False)
    assert len(t) == 3

def test_tqdm_len_mutant_M7():
    t = tqdm([1, 2, 3], gui=False)
    assert len(t) == 3

# Hypothesis property tests for format_sizeof

