import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def _make_formats(vcodec=None, acodec=None, ext=None):
    return [{'vcodec': vcodec, 'acodec': acodec, 'ext': ext}]




