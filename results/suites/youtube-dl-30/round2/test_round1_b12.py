import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def syntax_error(note, start):
    message = (
        'Invalid format specification: '
        '{0}\n\t{1}\n\t{2}^'.format(note, note, ' ' * start[1]))
    return SyntaxError(message)


# Add more specific tests for each operator and type of selector if needed
