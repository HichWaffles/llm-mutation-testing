import pytest
import io
import tokenize
from youtube_dl.YoutubeDL import YoutubeDL

def syntax_error(note, start):
    message = (
        'Invalid format specification: '
        '{0}\n\t{1}\n\t{2}^'.format(note, format_spec, ' ' * start[1]))
    return SyntaxError(message)




