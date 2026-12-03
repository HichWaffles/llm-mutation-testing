import pytest
from youtube_dl.YoutubeDL import YoutubeDL
import tokenize

def test_parse_filter_missing_closing_bracket():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError) as exc_info:
        ydl.build_format_selector("format[")
    assert "Invalid format specification" in str(exc_info.value)


def test_parse_filter_missing_opening_bracket():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError) as exc_info:
        ydl.build_format_selector("format]")
    assert "Invalid format specification" in str(exc_info.value)












