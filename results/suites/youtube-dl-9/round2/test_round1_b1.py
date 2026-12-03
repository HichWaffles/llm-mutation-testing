import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def test_syntax_error_missing_closing_bracket():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError) as exc_info:
        ydl.build_format_selector('foo[')
    assert 'Invalid format specification: Missing closing/opening brackets or parenthesis' in str(exc_info.value)

