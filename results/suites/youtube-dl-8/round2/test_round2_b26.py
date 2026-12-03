import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def test_single_all():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('all')
    formats = [{'ext': 'mp4'}, {'ext': 'webm'}]
    selected_formats = list(selector(formats))
    assert selected_formats == formats





def test_single_extension():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('mp4')
    formats = [{'ext': 'mp4'}, {'ext': 'webm'}]
    selected_formats = list(selector(formats))
    assert selected_formats == [{'ext': 'mp4'}]

def test_single_format_id():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('18')
    formats = [{'format_id': '18'}, {'format_id': '22'}]
    selected_formats = list(selector(formats))
    assert selected_formats == [{'format_id': '18'}]


