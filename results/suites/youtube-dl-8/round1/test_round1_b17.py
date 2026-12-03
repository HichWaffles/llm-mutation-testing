import pytest
from youtube_dl.YoutubeDL import YoutubeDL, tokenize

def test_parse_format_selection_error_missing_closing_bracket():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector("best]")

def test_parse_format_selection_error_missing_opening_bracket():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector("best[")










