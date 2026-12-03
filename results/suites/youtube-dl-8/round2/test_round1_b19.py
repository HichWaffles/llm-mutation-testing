import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def _parse_format_selection(tokens):
    selectors = []
    current_selector = None
    for type, string, start, _, _ in tokens:
        if type == getattr(tokenize, 'ENCODING', None):
            continue
        elif type in [tokenize.NAME, tokenize.NUMBER]:
            current_selector = FormatSelector(SINGLE, string, [])
        elif type == tokenize.OP:
            if isinstance(string, str) and string == ')':
                break
            # Other cases unchanged ...
