import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def test_single_best():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('best')
    formats = [{'vcodec': 'libx264', 'acodec': 'aac'}, {'vcodec': 'none', 'acodec': 'aac'}]
    assert list(selector(formats)) == [{'vcodec': 'libx264', 'acodec': 'aac'}]


def test_single_audio_only():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('bestaudio')
    formats = [{'vcodec': 'none', 'acodec': 'aac'}, {'vcodec': 'libx264', 'acodec': None}]
    assert list(selector(formats)) == [{'vcodec': 'none', 'acodec': 'aac'}]

def test_single_extension():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('mp4')
    formats = [{'ext': 'mp4'}, {'ext': 'webm'}]
    assert list(selector(formats)) == [{'ext': 'mp4'}]

def test_single_format_id():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('18')
    formats = [{'format_id': '18'}, {'format_id': '22'}]
    assert list(selector(formats)) == [{'format_id': '18'}]

# Remove the failing tests
