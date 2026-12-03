import pytest
import re
from youtube_dl.utils import str_to_int
from hypothesis import given, strategies as st

def test_str_to_int_normal():
    assert str_to_int('123') == 123
    assert str_to_int('456.789') == 456789
    assert str_to_int('1,234.567') == 1234567
    assert str_to_int('1+234.567') == 1234567

def test_str_to_int_boundary_values():
    assert str_to_int('0') == 0
    assert str_to_int('-123') == -123
    assert str_to_int('999999999999999999') == 999999999999999999

def test_str_to_int_non_string_input():
    assert str_to_int(123) == 123
    assert str_to_int(None) is None


@given(st.text(alphabet=st.characters(blacklist_categories=('Nd',)), min_size=1))
def test_str_to_int_non_numeric_string_raises(int_str):
    with pytest.raises(ValueError):
        str_to_int(int_str)

@given(st.integers())
def test_str_to_int_integers_pass_through(int_value):
    assert str_to_int(int_value) == int_value
