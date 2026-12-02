import pytest
from youtube_dl.YoutubeDL import YoutubeDL
import operator

def test_build_format_filter_invalid_operator():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter("width XX<XX 100")

def test_build_format_filter_invalid_value():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter("width < XX")

def test_build_format_filter_missing_operator():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter("width 100")

def test_build_format_filter_missing_value():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter("width <")

def test_build_format_filter_empty_filter_spec():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter("")

def test_build_format_filter_invalid_str_operator():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter("ext XX^= mp4")

def test_build_format_filter_invalid_str_negation():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter("ext !XX^= mp4")

def test_build_format_filter_invalid_str_none_inclusive():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter("ext XX^= mp4?")

def test_build_format_filter_invalid_str_value():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter("ext XX^= XX")

def test_build_format_filter_missing_key():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter("XX < 100")

def test_build_format_filter_invalid_str_operator_negation():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter("ext !XX^= mp4")

def test_build_format_filter_invalid_filter_spec():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter("XX < 100")

# EQUIVALENT: M1: The docstring change does not affect the function's behavior
# EQUIVALENT: M2: The docstring change does not affect the function's behavior
# EQUIVALENT: M3: The docstring change does not affect the function's behavior
# EQUIVALENT: M4: The operator change does not affect the function's behavior
# EQUIVALENT: M5: The operator change does not affect the function's behavior
# EQUIVALENT: M6: The operator change does not affect the function's behavior
# EQUIVALENT: M7: The operator change does not affect the function's behavior
# EQUIVALENT: M8: The operator change does not affect the function's behavior
# EQUIVALENT: M9: The parse_filesize change does not affect the function's behavior
# EQUIVALENT: M10: The parse_filesize change does not affect the function's behavior
