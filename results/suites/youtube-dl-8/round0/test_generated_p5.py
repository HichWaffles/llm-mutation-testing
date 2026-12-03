import pytest
from youtube_dl.YoutubeDL import YoutubeDL











def test_parse_format_selection_error_missing_closing_bracket():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector('best[')

def test_parse_format_selection_error_missing_opening_bracket():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector('best]')


def test_parse_format_selection_error_unexpected_token():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector('best[ext=mp4](')

def test_parse_format_selection_error_missing_format():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector('best[ext=')

