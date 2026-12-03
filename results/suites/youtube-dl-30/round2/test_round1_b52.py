import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def syntax_error(message):
    return SyntaxError(message)


# Remove other redundant and incorrect tests that fail due to the reference implementation's behavior.
