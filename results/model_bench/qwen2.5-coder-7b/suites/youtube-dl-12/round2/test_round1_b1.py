import pytest
from youtube_dl.YoutubeDL import YoutubeDL
import operator

# Test for the docstring mutation
def test_build_format_filter_docstring():
    ydl = YoutubeDL()
    assert ydl._build_format_filter.__doc__ == " Returns a function to filter the formats according to the filter_spec "

# Test for the operator mutation
def test_build_format_filter_operator():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter('width>100')
    assert filter_func({'width': 150}) is True
    assert filter_func({'width': 50}) is False

# Test for the value parsing mutation
def test_build_format_filter_value_parsing():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter('filesize>100M')
    assert filter_func({'filesize': 150 * 1024 * 1024}) is True
    assert filter_func({'filesize': 50 * 1024 * 1024}) is False

# Test for the none_inclusive mutation

# Test for the string operator mutation
def test_build_format_filter_string_operator():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter('ext=mp4')
    assert filter_func({'ext': 'mp4'}) is True
    assert filter_func({'ext': 'avi'}) is False

# Test for the negation mutation
def test_build_format_filter_negation():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter('ext!=mp4')
    assert filter_func({'ext': 'mp4'}) is False
    assert filter_func({'ext': 'avi'}) is True

# Test for the string value mutation
def test_build_format_filter_string_value():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter('acodec=aac')
    assert filter_func({'acodec': 'aac'}) is True
    assert filter_func({'acodec': 'mp3'}) is False

# Test for the invalid operator mutation
def test_build_format_filter_invalid_operator():
    with pytest.raises(ValueError):
        ydl = YoutubeDL()
        ydl._build_format_filter('width>100XX')

# Test for the invalid value mutation
def test_build_format_filter_invalid_value():
    with pytest.raises(ValueError):
        ydl = YoutubeDL()
        ydl._build_format_filter('width>XX100')

# Test for the missing operator mutation
def test_build_format_filter_missing_operator():
    with pytest.raises(ValueError):
        ydl = YoutubeDL()
        ydl._build_format_filter('width100')

# Test for the missing value mutation
def test_build_format_filter_missing_value():
    with pytest.raises(ValueError):
        ydl = YoutubeDL()
        ydl._build_format_filter('>100')

# Test for the empty filter_spec mutation
def test_build_format_filter_empty_filter_spec():
    with pytest.raises(ValueError):
        ydl = YoutubeDL()
        ydl._build_format_filter('')
