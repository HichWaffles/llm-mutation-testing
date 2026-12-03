import pytest
from tqdm._tqdm import tqdm

def test_unit_custom():
    # Ensure custom unit is accepted
    bar = tqdm(unit='XXitXX')
    assert bar.unit == 'XXitXX'

def test_unit_uppercase():
    # Ensure uppercase unit is accepted
    bar = tqdm(unit='IT')
    assert bar.unit == 'IT'

def test_unit_scale_true():
    # Ensure unit_scale=True is accepted
    bar = tqdm(unit_scale=True)
    assert bar.unit_scale is True

def test_dynamic_ncols_false():
    # Ensure dynamic_ncols=False is accepted
    bar = tqdm(dynamic_ncols=False)
    assert bar.dynamic_ncols is False

def test_smoothing_zero():
    # Ensure smoothing=0 is accepted
    bar = tqdm(smoothing=0)
    assert bar.smoothing == 0

def test_smoothing_non_zero():
    # Ensure smoothing=0.3 is accepted
    bar = tqdm(smoothing=0.3)
    assert bar.smoothing == 0.3

def test_bar_format():
    # Ensure custom bar_format is accepted
    bar = tqdm(bar_format='{l_bar}{bar}{r_bar}')
    assert bar.bar_format == '{l_bar}{bar}{r_bar}'

def test_unit_divisor_custom():
    # Ensure custom unit_divisor is accepted
    bar = tqdm(unit_divisor=1024)
    assert bar.unit_divisor == 1024

def test_ascii_true():
    # Ensure ascii=True is accepted
    bar = tqdm(ascii=True)
    assert bar.ascii is True

def test_ascii_false():
    # Ensure ascii=False is accepted
    bar = tqdm(ascii=False)
    assert bar.ascii is False



def test_ascii_nonascii():
    # Ensure ascii with non-ASCII characters is accepted
    bar = tqdm(ascii='äöü')
    assert bar.ascii == 'äöü'

def test_ncols_none():
    # Ensure ncols=None is accepted
    bar = tqdm(ncols=None)
    assert bar.ncols is None



def test_mininterval_zero():
    # Ensure mininterval=0 is accepted
    bar = tqdm(mininterval=0)
    assert bar.mininterval == 0

def test_maxinterval_zero():
    # Ensure maxinterval=0 is accepted
    bar = tqdm(maxinterval=0)
    assert bar.maxinterval == 0


def test_ascii_true_in_kwargs():
    # Ensure ascii=True in kwargs is accepted
    bar = tqdm(**{'ascii': True})
    assert bar.ascii is True

def test_ascii_false_in_kwargs():
    # Ensure ascii=False in kwargs is accepted
    bar = tqdm(**{'ascii': False})
    assert bar.ascii is False
