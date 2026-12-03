import pytest
from youtube_dl.YoutubeDL import YoutubeDL


def syntax_error(note, start):
    message = (
        'Invalid format specification: '
        '{0}\n\t{1}\n\t{2}^'.format(note, note, ' ' * (start[1] + len(note) // 2)))
    return SyntaxError(message)


# Test cases for mutant M31



# Test cases for mutant M32



# Test cases for mutant M33



# Test cases for mutant M34



# Test cases for mutant M35



# Test cases for mutant M36



# Coverage gaps
