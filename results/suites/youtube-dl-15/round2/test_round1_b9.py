import re
import pytest
from youtube_dl.utils import js_to_json
from hypothesis import given, strategies as st

def test_js_to_json_mutant_m81():
    input_code = '"\\x"'
    expected_output = '"\\u00"'
    assert js_to_json(input_code) == expected_output


@given(st.integers())
def test_js_to_json_integers(number):
    input_code = str(number)
    expected_output = str(number)
    assert js_to_json(input_code) == expected_output


@given(st.booleans())
def test_js_to_json_booleans(boolean):
    input_code = str(boolean).lower()
    expected_output = str(boolean).lower()
    assert js_to_json(input_code) == expected_output



@given(st.text())
def test_js_to_json_strings_with_comments(text):
    input_code = f'"{text}"'
    expected_output = f'"{text}"'
    assert js_to_json(input_code) == expected_output


@given(st.text())
def test_js_to_json_strings_with_leading_trailing_whitespace(text):
    input_code = f' "{text} "'
    expected_output = f' "{text} "'
    assert js_to_json(input_code) == expected_output






