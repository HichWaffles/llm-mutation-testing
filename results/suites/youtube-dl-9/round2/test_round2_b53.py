import pytest
from youtube_dl.YoutubeDL import YoutubeDL
import io
import tokenize



def test_restore_last_token():
    ydl = YoutubeDL()
    stream = io.BytesIO("ext=mp4".encode('utf-8'))
    tokens = list(tokenize.tokenize(stream.readline))
    token_iter = TokenIterator(tokens)
    next(token_iter)
    token_iter.restore_last_token()
    assert token_iter.counter == 0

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
