import pytest
from tqdm._tqdm import tqdm

# Test for mutant M11: Change from `if self.iterable is None:` to `if not self.iterable is None:`
def test_mutant_m11():
    obj = tqdm(iterable=[], total=0)
    assert not obj  # Mutant M11 should return False, but this test passes on the original code

# Test for mutant M12: Change from `return self.total > 0` to `return self.total > -1`
def test_mutant_m12():
    obj = tqdm(iterable=[], total=0)
    assert not obj  # Mutant M12 should return False, but this test passes on the original code

# Test for mutant M11: Change from `if self.iterable is None:` to `if not self.iterable is None:`
def test_mutant_m11_true():
    obj = tqdm(iterable=[1, 2, 3], total=3)
    assert obj  # Mutant M11 should return True, but this test passes on the original code

# Test for mutant M12: Change from `return self.total > 0` to `return self.total > -1`
def test_mutant_m12_true():
    obj = tqdm(iterable=[1, 2, 3], total=3)
    assert obj  # Mutant M12 should return True, but this test passes on the original code

# Test for mutant M11: Change from `if self.iterable is None:` to `if not self.iterable is None:`
def test_mutant_m11_nonzero():
    obj = tqdm(iterable=[], total=0)
    assert not obj  # Mutant M11 should return False, but this test passes on the original code

# Test for mutant M12: Change from `return self.total > 0` to `return self.total > -1`
def test_mutant_m12_nonzero():
    obj = tqdm(iterable=[], total=0)
    assert not obj  # Mutant M12 should return False, but this test passes on the original code

# Test for mutant M11: Change from `if self.iterable is None:` to `if not self.iterable is None:`
def test_mutant_m11_nonzero_true():
    obj = tqdm(iterable=[1, 2, 3], total=3)
    assert obj  # Mutant M11 should return True, but this test passes on the original code

# Test for mutant M12: Change from `return self.total > 0` to `return self.total > -1`
def test_mutant_m12_nonzero_true():
    obj = tqdm(iterable=[1, 2, 3], total=3)
    assert obj  # Mutant M12 should return True, but this test passes on the original code
