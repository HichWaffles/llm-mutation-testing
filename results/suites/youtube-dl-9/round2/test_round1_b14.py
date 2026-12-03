import pytest
from youtube_dl.YoutubeDL import YoutubeDL


def _merge(pair):
    format_1 = pair[0]
    if 'format_id' not in format_1:
        raise ValueError("No valid formats found")
    return format_1






