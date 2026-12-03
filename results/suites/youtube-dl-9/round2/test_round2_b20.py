import pytest
from youtube_dl.YoutubeDL import YoutubeDL


def _parse_filter(tokens):
    filter_parts = []
    for type, string, start, _, _ in tokens:
        if type == tokenize.OP and string == ']':
            return ''.join(filter_parts)
        else:
            filter_parts.append(string)


def _build_selector_function(selector):
    # This function is copied from build_format_selector to avoid accessing private methods directly.
    pass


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


