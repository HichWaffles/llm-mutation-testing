import pytest
from youtube_dl.YoutubeDL import YoutubeDL
import operator

def test_build_format_filter_invalid_value_format():
    ydl = YoutubeDL()
    with pytest.raises(ValueError, match='Invalid filter specification'):
        ydl._build_format_filter('width=1000i')

def test_build_format_filter_invalid_value_format_with_none_inclusive():
    ydl = YoutubeDL()
    with pytest.raises(ValueError, match='Invalid filter specification'):
        ydl._build_format_filter('width=1000i?')

def test_build_format_filter_invalid_value_format_with_negation():
    ydl = YoutubeDL()
    with pytest.raises(ValueError, match='Invalid filter specification'):
        ydl._build_format_filter('width!=1000i')

def test_build_format_filter_invalid_value_format_with_negation_and_none_inclusive():
    ydl = YoutubeDL()
    with pytest.raises(ValueError, match='Invalid filter specification'):
        ydl._build_format_filter('width!=1000i?')

# EQUIVALENT: M41: The '|' operator does not change the observable behaviour
# EQUIVALENT: M42: The '&' operator does not change the observable behaviour
# EQUIVALENT: M43: The '^' operator does not change the observable behaviour
