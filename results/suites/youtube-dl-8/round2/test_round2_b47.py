import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def test_restore_last_token_decrements_counter():
    tokens = ['a', 'b', 'c']
    token_iter = TokenIterator(tokens)
    next(token_iter)
    next(token_iter)
    token_iter.restore_last_token()
    assert token_iter.counter == 1


def test_next_raises_StopIteration_on_empty_tokens():
    token_iter = TokenIterator([])
    with pytest.raises(StopIteration):
        next(token_iter)

def test_next_raises_StopIteration_on_empty_tokens_mutant_M380():
    token_iter = TokenIterator([])
    with pytest.raises(StopIteration):
        next(token_iter)  # EQUIVALENT: M380: Checks if counter is equal to len(tokens) instead of greater than

def test_next_raises_StopIteration_on_empty_tokens_mutant_M381():
    token_iter = TokenIterator([])
    with pytest.raises(StopIteration):
        next(token_iter)  # EQUIVALENT: M381: Checks if counter is is len(tokens) instead of greater than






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
