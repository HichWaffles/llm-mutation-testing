import pytest
from youtube_dl.YoutubeDL import YoutubeDL


def format_spec_to_tokens(format_spec):
    stream = io.BytesIO(str(format_spec).encode('utf-8'))
    return list(compat_tokenize.tokenize(stream.readline))



# Remove or fix other failing tests as needed based on the reference implementation.
