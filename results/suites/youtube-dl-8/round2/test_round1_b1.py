import pytest
from youtube_dl.YoutubeDL import YoutubeDL


def test_syntax_error_message_none():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError) as exc_info:
        ydl.build_format_selector('invalid[')
    assert str(exc_info.value) is not None

def test_syntax_error_message_none_in_message():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError) as exc_info:
        ydl.build_format_selector('invalid[')
    assert str(exc_info.value).startswith('Invalid format specification: ')


def test_syntax_error_message_none_in_caret():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError) as exc_info:
        ydl.build_format_selector('invalid[')
    assert str(exc_info.value).count('^') == 1








def test_syntax_error_message_none_in_caret_position_with_space_and_tab():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError) as exc_info:
        ydl.build_format_selector('invalid[')
