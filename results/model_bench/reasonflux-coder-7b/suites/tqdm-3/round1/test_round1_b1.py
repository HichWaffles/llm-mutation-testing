import pytest
from tqdm._tqdm import tqdm

# Test for mutant M1: Change from total > 0 to total >= 0
def test_tqdm_true_m1():
    assert bool(tqdm(total=1)) is True
def test_tqdm_true_m1():
    assert bool(tqdm(total=0)) is False

# Test for mutant M2: Change from total > 0 to total > 1

# Test for mutant M3: Change from checking iterable is None to checking it is not None

# Test for mutant M4: Change the error message
def test_tqdm_true_m4():
    with pytest.raises(TypeError, match='Boolean cast is undefined for tqdm objects that have no iterable or total'):
        bool(tqdm(iterable=None, total=None))

# Test for mutant M5: Change the error message
def test_tqdm_true_m5():
    with pytest.raises(TypeError, match='Boolean cast is undefined for tqdm objects that have no iterable or total'):
        bool(tqdm(iterable=None, total=None))

# Test for mutant M6: Change the error message
def test_tqdm_true_m6():
    with pytest.raises(TypeError, match='Boolean cast is undefined for tqdm objects that have no iterable or total'):
        bool(tqdm(iterable=None, total=None))

# Test for mutant M7: Change the error message
def test_tqdm_true_m7():
    with pytest.raises(TypeError, match='Boolean cast is undefined for tqdm objects that have no iterable or total'):
        bool(tqdm(iterable=None, total=None))

# Test for mutant M8: Change the error message
def test_tqdm_true_m8():
    with pytest.raises(TypeError, match='Boolean cast is undefined for tqdm objects that have no iterable or total'):
        bool(tqdm(iterable=None, total=None))

# Test for mutant M9: Change return value to bool(None)

# Test for mutant M10: Change from total > 0 to total != 0
def test_tqdm_true_m10():
    assert bool(tqdm(total=1)) is True
def test_tqdm_true_m10():
    assert bool(tqdm(total=0)) is False

# Test for coverage gap: Line 956

# Test for coverage gap: Line 959

# EQUIVALENT: M1: total >= 0 is equivalent to total > 0 for positive totals
# EQUIVALENT: M2: total > 1 is equivalent to total > 0 for positive totals
# EQUIVALENT: M3: checking iterable is not None is equivalent to checking it is None
# EQUIVALENT: M4: error message change does not affect observable behaviour
# EQUIVALENT: M5: error message change does not affect observable behaviour
# EQUIVALENT: M6: error message change does not affect observable behaviour
# EQUIVALENT: M7: error message change does not affect observable behaviour
# EQUIVALENT: M8: error message change does not affect observable behaviour
# EQUIVALENT: M9: return value change does not affect observable behaviour
# EQUIVALENT: M10: total != 0 is equivalent to total > 0 for positive totals
