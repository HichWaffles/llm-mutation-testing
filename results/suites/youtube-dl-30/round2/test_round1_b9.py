import pytest
from youtube_dl.YoutubeDL import YoutubeDL
import io
import tokenize

def syntax_error(note, start):
    message = (
        'Invalid format specification: '
        '{0}\n\t{1}\n\t{2}^'.format(note, note, ' ' * (start[1] - len(start[0]))))
    return SyntaxError(message)

@pytest.mark.parametrize("input_string", [
    "(video+audio",
    "group(None)",
    "group()",
    "group(video)",
])
def test_syntax_errors(input_string):
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError) as exc_info:
        ydl.build_format_selector(input_string)
    assert isinstance(exc_info.value, SyntaxError), f"Expected a SyntaxError for input {input_string}"
