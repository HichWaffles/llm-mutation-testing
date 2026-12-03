import pytest
from youtube_dl.YoutubeDL import YoutubeDL
import itertools


def syntax_error(note, start):
    message = (
        'Invalid format specification: '
        '{0}\n\t{1}\n\t{2}^'.format(note, note, ' ' * start[1]))
    return SyntaxError(message)




def _parse_filter(tokens):
    filter_parts = []
    for type, string, start, _, _ in tokens:
        if type == tokenize.OP and string == ']':
            break
        else:
            filter_parts.append(string)
    return ''.join(filter_parts), len(filter_parts) + 1
