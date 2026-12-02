import pytest
from youtube_dl.YoutubeDL import YoutubeDL
import operator

# test_build_format_filter_valid_keys
def test_build_format_filter_valid_keys():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter('width>100')
    assert filter_func({'width': 150}) is True
    assert filter_func({'width': 50}) is False

# test_build_format_filter_invalid_operator
def test_build_format_filter_invalid_operator():
    with pytest.raises(ValueError):
        ydl = YoutubeDL()
        ydl._build_format_filter('width<>100')

# test_build_format_filter_invalid_value
def test_build_format_filter_invalid_value():
    with pytest.raises(ValueError):
        ydl = YoutubeDL()
        ydl._build_format_filter('width>abc')

# test_mutant_M81

# test_mutant_M82

# test_mutant_M83

# test_mutant_M84

# test_mutant_M85

# test_mutant_M86

# test_mutant_M87
def test_mutant_M87():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter('width>100')
    assert filter_func({'width': 150}) is True

# test_mutant_M88
def test_mutant_M88():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter('width>100')
    assert filter_func({'width': 150}) is True

# test_mutant_M89

# test_mutant_M90
