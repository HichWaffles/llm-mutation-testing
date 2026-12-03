import pytest
from youtube_dl.YoutubeDL import YoutubeDL
import tokenize

def test_parse_filter_missing_closing_bracket():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector('foo[')

def test_parse_filter_missing_opening_bracket():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector('foo]')

def test_parse_filter_invalid_character():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl.build_format_selector('foo[XX]')




























































