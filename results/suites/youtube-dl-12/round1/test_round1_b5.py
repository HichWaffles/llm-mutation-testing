import pytest
import operator
import re
from youtube_dl.YoutubeDL import YoutubeDL

def test_build_format_filter_invalid_operator():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('width<')

def test_build_format_filter_invalid_key():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('invalid_key=100')

def test_build_format_filter_invalid_value():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('width=abc')

def test_build_format_filter_invalid_value_with_unit():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('width=abcK')

def test_build_format_filter_invalid_value_with_unit_suffix():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('width=100Kx')

def test_build_format_filter_invalid_value_with_unit_prefix():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('width=x100K')

def test_build_format_filter_invalid_value_with_unit_suffix_and_prefix():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('width=x100Kx')

def test_build_format_filter_invalid_value_with_unit_suffix_and_prefix_and_unit():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('width=x100KxM')

def test_build_format_filter_invalid_value_with_unit_suffix_and_prefix_and_unit_and_value():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('width=x100KxM100')

def test_build_format_filter_invalid_value_with_unit_suffix_and_prefix_and_unit_and_value_and_operator():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('width=x100KxM100>')

def test_build_format_filter_invalid_value_with_unit_suffix_and_prefix_and_unit_and_value_and_operator_and_value():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('width=x100KxM100>100')

def test_build_format_filter_invalid_value_with_unit_suffix_and_prefix_and_unit_and_value_and_operator_and_value_and_unit():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('width=x100KxM100>100K')

def test_build_format_filter_invalid_value_with_unit_suffix_and_prefix_and_unit_and_value_and_operator_and_value_and_unit_and_value():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('width=x100KxM100>100K100')

def test_build_format_filter_invalid_value_with_unit_suffix_and_prefix_and_unit_and_value_and_operator_and_value_and_unit_and_value_and_unit():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('width=x100KxM100>100K100K')

def test_build_format_filter_invalid_value_with_unit_suffix_and_prefix_and_unit_and_value_and_operator_and_value_and_unit_and_value_and_unit_and_value():
    ydl = YoutubeDL()
