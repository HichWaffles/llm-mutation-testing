import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def test_single_format_selector_all():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('all')
    formats = [{'ext': 'mp4'}, {'ext': 'webm'}, {'ext': 'flv'}]
    result = list(selector(formats))
    assert result == formats

def test_single_format_selector_extension():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('mp4')
    formats = [{'ext': 'mp4'}, {'ext': 'webm'}, {'ext': 'flv'}]
    result = list(selector(formats))
    assert result == [{'ext': 'mp4'}]






def test_single_format_selector_invalid_format_id():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('invalid_id')
    formats = [{'format_id': '18'}, {'format_id': '137'}, {'format_id': 'none'}]
    result = list(selector(formats))
    assert result == []
