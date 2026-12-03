import pytest
from youtube_dl.YoutubeDL import YoutubeDL








def test_syntax_error_missing_closing_bracket():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError) as excinfo:
        ydl.build_format_selector('best[')
    assert 'Missing closing/opening brackets or parenthesis' in str(excinfo.value)


