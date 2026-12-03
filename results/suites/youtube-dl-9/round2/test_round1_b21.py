import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def syntax_error(note):
    return SyntaxError(f'Invalid format specification: {note}')


# Add more specific error messages if needed
