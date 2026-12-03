import pytest
from tqdm._tqdm import tqdm

def test_init_with_leave_false():
    # Mutant M1: leave=False
    pbar = tqdm(iterable=range(10), leave=False)
    assert pbar.leave is False

def test_init_with_mininterval():
    # Mutant M2: mininterval=1.1
    pbar = tqdm(iterable=range(10), mininterval=1.1)
    assert pbar.mininterval == 1.1

def test_init_with_maxinterval():
    # Mutant M3: maxinterval=11.0
    pbar = tqdm(iterable=range(10), maxinterval=11.0)
    assert pbar.maxinterval == 11.0

def test_init_with_unit():
    # Mutant M4: unit='XXitXX'
    pbar = tqdm(iterable=range(10), unit='XXitXX')
    assert pbar.unit == 'XXitXX'

def test_init_with_unit_uppercase():
    # Mutant M5: unit='IT'
    pbar = tqdm(iterable=range(10), unit='IT')
    assert pbar.unit == 'IT'

def test_init_with_unit_scale_true():
    # Mutant M6: unit_scale=True
    pbar = tqdm(iterable=range(10), unit_scale=True)
    assert pbar.unit_scale is True

def test_init_with_smoothing():
    # Mutant M7: smoothing=1.3
    pbar = tqdm(iterable=range(10), smoothing=1.3)
    assert pbar.smoothing == 1.3

def test_init_with_unit_divisor():
    # Mutant M8: unit_divisor=1001
    pbar = tqdm(iterable=range(10), unit_divisor=1001)
    assert pbar.unit_divisor == 1001

def test_init_with_gui_true():
    # Mutant M9: gui=True
    pbar = tqdm(iterable=range(10), gui=True)
    assert pbar.gui is True

# EQUIVALENT: M127: The original code does not have a default value for leave, so this mutant cannot be detected by the existing tests.
