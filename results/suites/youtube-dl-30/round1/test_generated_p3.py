import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def test_build_format_selector_single_all():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('all')
    formats = [{'ext': 'mp4'}, {'ext': 'webm'}, {'ext': 'flv'}]
    result = list(selector(formats))
    assert result == formats



