import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def test_single_best():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('best')
    formats = [{'vcodec': 'libx264', 'acodec': 'aac'}, {'vcodec': 'none', 'acodec': 'aac'}]
    selected = list(selector(formats))
    assert selected == [{'vcodec': 'libx264', 'acodec': 'aac'}]


def test_single_audio_only():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('bestaudio')
    formats = [{'vcodec': 'none', 'acodec': 'aac'}, {'vcodec': 'libx264', 'acodec': 'none'}]
    selected = list(selector(formats))
    assert selected == [{'vcodec': 'none', 'acodec': 'aac'}]

def test_single_extension():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('mp4')
    formats = [{'ext': 'mp4'}, {'ext': 'webm'}]
    selected = list(selector(formats))
    assert selected == [{'ext': 'mp4'}]

def test_single_format_id():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('18')
    formats = [{'format_id': '18'}, {'format_id': '22'}]
    selected = list(selector(formats))
    assert selected == [{'format_id': '18'}]




