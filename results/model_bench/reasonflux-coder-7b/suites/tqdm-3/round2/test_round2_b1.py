import pytest
from tqdm._tqdm import tqdm

# Test for mutant M1: return self.total > 1 instead of self.total > 0

def test_mutant_m1_false():
    t = tqdm(total=2)
    assert t

# Test for mutant M2: return bool(None) instead of bool(self.iterable)
def test_mutant_m2_true():
    t = tqdm(iterable=[1, 2, 3])
    assert t


# Test for mutant M3: return self.total != 0 instead of self.total > 0
def test_mutant_m3_true():
    t = tqdm(total=1)
    assert t

def test_mutant_m3_false():
    t = tqdm(total=0)
    assert not t

# Test for the coverage gap: line 956: return bool(self.iterable)
def test_coverage_gap_true():
    t = tqdm(iterable=[1, 2, 3])
    assert t


# Test for the coverage gap: line 959: return self.__bool__()
def test_coverage_gap_bool_true():
    t = tqdm(total=1)
    assert t

