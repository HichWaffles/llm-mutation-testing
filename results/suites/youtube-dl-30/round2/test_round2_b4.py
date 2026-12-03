import pytest
import io
from youtube_dl.YoutubeDL import YoutubeDL


def syntax_error(note, start):
    message = (
        'Invalid format specification: '
        '{0}\n\t{1}\n\t{2}^'.format(note, note, ' ' * (start[1] + len(note))))
    return SyntaxError(message)










