import pytest
import re
from youtube_dl.utils import str_to_int
from hypothesis import given, strategies as st

def test_str_to_int_normal():
    assert str_to_int('123') == 123
    assert str_to_int('456.78') == 45678
    assert str_to_int('999,999') == 999999
    assert str_to_int('123+456') == 123456


def test_str_to_int_boundary_values():
    assert str_to_int('0') == 0
    assert str_to_int('-1') == -1
    assert str_to_int('2147483647') == 2147483647
    assert str_to_int('-2147483648') == -2147483648



# Hypothesis property test
