import pytest
from youtube_dl.YoutubeDL import YoutubeDL


# Test that the function correctly parses a valid filter specification
def test_build_format_selector_valid():
    ydl = YoutubeDL()
    result = ydl.build_format_selector('[ext=mp4]')
    expected_result = lambda formats: [format for format in formats if format['ext'] == 'mp4']
    assert next(result([{'ext': 'mp4'}, {'ext': 'webm'}])) == {'ext': 'mp4'}

# Test that the function raises a SyntaxError when the filter specification is missing a closing bracket
def test_build_format_selector_missing_closing_bracket():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector('[ext=mp4')

# Test that the function raises a SyntaxError when the filter specification is missing an opening bracket
def test_build_format_selector_missing_opening_bracket():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector('ext=mp4]')




class TokenIterator(object):
    def __init__(self, tokens):
        self.tokens = tokens
        self.counter = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.counter >= len(self.tokens):
            raise StopIteration()
        value = self.tokens[self.counter]
        self.counter += 1
        return value

    next = __next__

    def restore_last_token(self):
        self.counter -= 1
