import pytest
import io
import tokenize
from youtube_dl.YoutubeDL import YoutubeDL

def test_build_format_selector_single_all():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('all')
    formats = [{'ext': 'mp4'}, {'ext': 'webm'}, {'ext': 'flv'}]
    result = list(selector(formats))
    assert result == [{'ext': 'mp4'}, {'ext': 'webm'}, {'ext': 'flv'}]





def test_build_format_selector_single_extension():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('mp4')
    formats = [{'ext': 'mp4'}, {'ext': 'webm'}, {'ext': 'flv'}]
    result = list(selector(formats))
    assert result == [{'ext': 'mp4'}]

def test_build_format_selector_single_format_id():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('136')
    formats = [{'format_id': '136'}, {'format_id': '137'}, {'format_id': '138'}]
    result = list(selector(formats))
    assert result == [{'format_id': '136'}]

def test_build_format_selector_single_no_formats():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('all')
    formats = []
    result = list(selector(formats))
    assert result == []

