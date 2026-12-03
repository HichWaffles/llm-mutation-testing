import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def test_single_all():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('all')
    formats = [{'ext': 'mp4'}, {'ext': 'webm'}]
    result = list(selector(formats))
    assert result == [{'ext': 'mp4'}, {'ext': 'webm'}]




def test_single_extension():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('mp4')
    formats = [{'ext': 'mp4'}, {'ext': 'webm'}]
    result = list(selector(formats))
    assert result == [{'ext': 'mp4'}]

def test_single_format_id():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('18')
    formats = [{'format_id': '18'}, {'format_id': '22'}]
    result = list(selector(formats))
    assert result == [{'format_id': '18'}]


def test_single_bestaudio():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('bestaudio')
    formats = [{'vcodec': 'none', 'acodec': 'mp3'}, {'vcodec': 'none', 'acodec': 'aac'}]
    result = list(selector(formats))
    assert result == [{'vcodec': 'none', 'acodec': 'aac'}] if any(f.get('acodec') != 'none' for f in formats) else []

def test_single_worstaudio():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('worstaudio')
    formats = [{'vcodec': 'none', 'acodec': 'mp3'}, {'vcodec': 'none', 'acodec': 'aac'}]
    result = list(selector(formats))
    assert result == [{'vcodec': 'none', 'acodec': 'mp3'}] if any(f.get('acodec') != 'none' for f in formats) else []


