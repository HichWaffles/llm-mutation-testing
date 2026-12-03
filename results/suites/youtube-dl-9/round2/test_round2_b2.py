import pytest
from youtube_dl.YoutubeDL import YoutubeDL



def test_syntax_error_missing_closing_bracket():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError) as exc_info:
        ydl.build_format_selector('best[')
    assert 'Invalid format specification' in str(exc_info.value)

def test_parse_filter_missing_closing_bracket():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError) as exc_info:
        ydl.build_format_selector('best[ext=mp4')
    assert 'Invalid format specification' in str(exc_info.value)

def test_parse_filter_missing_opening_bracket():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError) as exc_info:
        ydl.build_format_selector('best]ext=mp4[')
    assert 'Invalid format specification' in str(exc_info.value)

def test_parse_format_selection_comma_outside_group_or_choice():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError) as exc_info:
        ydl.build_format_selector('best,ext=mp4')
    assert 'Invalid format specification' in str(exc_info.value)
