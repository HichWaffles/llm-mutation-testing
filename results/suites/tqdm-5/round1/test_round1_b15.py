import pytest
from tqdm._tqdm import tqdm, TqdmDeprecationWarning, TqdmKeyError
import sys


def test_init_with_non_integer_position():
    with pytest.raises(TypeError):
        tqdm(position=3.14)

def test_init_with_postfix_as_string():
    tqdm(postfix="test")

def test_init_with_postfix_as_dict():
    tqdm(postfix={"key": "value"})

def test_init_with_ascii_true():
    tqdm(ascii=True)

def test_init_with_ascii_false():
    tqdm(ascii=False)

def test_init_with_smoothing_zero():
    tqdm(smoothing=0)

def test_init_with_smoothing_non_zero():
    tqdm(smoothing=0.5)

def test_init_with_bar_format_none():
    tqdm(bar_format=None)

def test_init_with_bar_format_unicode():
    tqdm(bar_format="█")

def test_init_with_bar_format_ascii():
    tqdm(bar_format="=")

def test_init_with_unit_default():
    tqdm()

def test_init_with_unit_custom():
    tqdm(unit="s")

def test_init_with_unit_scale_true():
    tqdm(unit_scale=True)

def test_init_with_unit_scale_false():
    tqdm(unit_scale=False)

def test_init_with_unit_divisor_default():
    tqdm()

def test_init_with_unit_divisor_custom():
    tqdm(unit_divisor=1000)

def test_init_with_gui_true():
    tqdm(gui=True)

def test_init_with_gui_false():
    tqdm(gui=False)
