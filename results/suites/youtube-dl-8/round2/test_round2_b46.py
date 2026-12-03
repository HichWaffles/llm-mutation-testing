import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def syntax_error(note, start):
    message = (
        'Invalid format specification: '
        '{0}\n\t{1}\n\t{2}^'.format(note, note, ' ' * start[1]))
    return SyntaxError(message)





def test_build_format_selector_unexpected_token():
    with pytest.raises(SyntaxError) as exc_info:
        ydl = YoutubeDL()
        ydl.build_format_selector("{format}!")
    assert str(exc_info.value).endswith('^')

def test_build_format_selector_missing_format():
    with pytest.raises(SyntaxError) as exc_info:
        ydl = YoutubeDL()
        ydl.build_format_selector("{}")
    assert str(exc_info.value).startswith('Invalid format specification')
