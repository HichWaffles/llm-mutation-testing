import pytest
from youtube_dl.YoutubeDL import YoutubeDL
import operator

def test_build_format_filter_mutant_M11():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('filesize<100b')

def test_build_format_filter_mutant_M12():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('filesize<100B')

def test_build_format_filter_mutant_M13():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('filesize<100B')

def test_build_format_filter_mutant_M14():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('filesize<100B')

def test_build_format_filter_mutant_M15():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('filesize<100B')

def test_build_format_filter_mutant_M16():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('filesize<100B')

def test_build_format_filter_mutant_M17():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('filesize<100B')

def test_build_format_filter_mutant_M18():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('filesize<100B')

def test_build_format_filter_mutant_M19():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('filesize<100B')


def test_build_format_filter_valid_size_spec():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter('filesize<100M')
    assert filter_func({'filesize': 100 * 1024 * 1024}) is False
    assert filter_func({'filesize': 50 * 1024 * 1024}) is True

def test_build_format_filter_valid_str_spec():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter('ext=mp4')
    assert filter_func({'ext': 'mp4'}) is True
    assert filter_func({'ext': 'avi'}) is False

def test_build_format_filter_valid_str_negation():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter('ext!=mp4')
    assert filter_func({'ext': 'mp4'}) is False
    assert filter_func({'ext': 'avi'}) is True

def test_build_format_filter_valid_str_wildcard():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter('ext*=mp4')
    assert filter_func({'ext': 'mp4'}) is True
    assert filter_func({'ext': 'avi'}) is False
    assert filter_func({'ext': 'mp4v2'}) is True


def test_build_format_filter_valid_str_suffix():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter('ext$=mp4')
    assert filter_func({'ext': 'mp4'}) is True
    assert filter_func({'ext': 'avi'}) is False
