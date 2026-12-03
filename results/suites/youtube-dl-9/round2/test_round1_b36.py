import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def test_single_format_selector_all():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('all')
    formats = [{'ext': 'mp4'}, {'ext': 'webm'}]
    selected_formats = list(selector(formats))
    assert selected_formats == [{'ext': 'mp4'}, {'ext': 'webm'}]

def test_single_format_selector_extension():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('mp4')
    formats = [{'ext': 'mp4'}, {'ext': 'webm'}]
    selected_formats = list(selector(formats))
    assert selected_formats == [{'ext': 'mp4'}]





