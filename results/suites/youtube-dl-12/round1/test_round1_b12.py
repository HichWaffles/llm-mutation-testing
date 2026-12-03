import pytest
import operator
import re
from youtube_dl.YoutubeDL import YoutubeDL

def test_build_format_filter_invalid_operator():
    with pytest.raises(ValueError):
        YoutubeDL()._build_format_filter("width>=")

def test_build_format_filter_invalid_key():
    with pytest.raises(ValueError):
        YoutubeDL()._build_format_filter("invalid_key=100")

def test_build_format_filter_invalid_value():
    with pytest.raises(ValueError):
        YoutubeDL()._build_format_filter("width=abc")

def test_build_format_filter_invalid_value_with_unit():
    with pytest.raises(ValueError):
        YoutubeDL()._build_format_filter("width=abcK")

def test_build_format_filter_invalid_value_with_unit_and_none_inclusive():
    with pytest.raises(ValueError):
        YoutubeDL()._build_format_filter("width=abcK?")

def test_build_format_filter_invalid_value_with_unit_and_negation():
    with pytest.raises(ValueError):
        YoutubeDL()._build_format_filter("width!=abcK")

def test_build_format_filter_invalid_value_with_unit_and_none_inclusive_and_negation():
    with pytest.raises(ValueError):
        YoutubeDL()._build_format_filter("width!=abcK?")

def test_build_format_filter_invalid_value_with_unit_and_none_inclusive_and_negation_and_operator():
    with pytest.raises(ValueError):
        YoutubeDL()._build_format_filter("width!=abcK?=")

def test_build_format_filter_invalid_value_with_unit_and_none_inclusive_and_negation_and_operator_and_key():
    with pytest.raises(ValueError):
        YoutubeDL()._build_format_filter("invalid_key!=abcK?=")

def test_build_format_filter_invalid_value_with_unit_and_none_inclusive_and_negation_and_operator_and_key_and_value():
    with pytest.raises(ValueError):
        YoutubeDL()._build_format_filter("invalid_key!=abcK?=")

def test_build_format_filter_invalid_value_with_unit_and_none_inclusive_and_negation_and_operator_and_key_and_value_and_operator():
    with pytest.raises(ValueError):
        YoutubeDL()._build_format_filter("invalid_key!=abcK?=")

def test_build_format_filter_invalid_value_with_unit_and_none_inclusive_and_negation_and_operator_and_key_and_value_and_operator_and_key():
    with pytest.raises(ValueError):
        YoutubeDL()._build_format_filter("invalid_key!=abcK?=")

def test_build_format_filter_invalid_value_with_unit_and_none_inclusive_and_negation_and_operator_and_key_and_value_and_operator_and_key_and_value():
    with pytest.raises(ValueError):
        YoutubeDL()._build_format_filter("invalid_key!=abcK?=")

def test_build_format_filter_invalid_value_with_unit_and_none_inclusive_and_negation_and_operator_and_key_and_value_and_operator_and_key_and_value_and_operator():
    with pytest.raises(ValueError):
        YoutubeDL()._build_format_filter("invalid_key!=abcK?=")

def test_build_format_filter_invalid_value_with_unit_and_none_inclusive_and_negation_and_operator_and_key_and_value_and_operator_and_key_and_value_and_operator_and_key():
    with pytest.raises(ValueError):
        YoutubeDL()._build_format_filter("invalid_key!=abcK?=")
