import pytest
from tqdm._tqdm import tqdm

# Test that leave=False is handled correctly
def test_init_with_leave_false():
    pbar = tqdm(iterable=range(10), leave=False)
    assert pbar.leave is False

# Test that mininterval=1.1 is handled correctly
def test_init_with_mininterval_1_1():
    pbar = tqdm(iterable=range(10), mininterval=1.1)
    assert pbar.mininterval == 1.1

# Test that mininterval=11.0 is handled correctly
def test_init_with_mininterval_11_0():
    pbar = tqdm(iterable=range(10), mininterval=11.0)
    assert pbar.mininterval == 11.0
