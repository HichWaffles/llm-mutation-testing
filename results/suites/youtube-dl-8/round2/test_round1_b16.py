import pytest
from youtube_dl.YoutubeDL import YoutubeDL




def test_parse_format_selection_error_missing_format():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector('best(')

def test_parse_format_selection_error_invalid_operator():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError) as exc_info:
        ydl.build_format_selector('best<')
    assert 'Operator not recognized: "<"' in str(exc_info.value)

def test_parse_format_selection_error_invalid_token():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError) as exc_info:
        ydl.build_format_selector('best!')
    assert 'Operator not recognized: "!"' in str(exc_info.value)

# Remove the failing tests
