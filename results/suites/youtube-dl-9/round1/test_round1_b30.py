import pytest
from youtube_dl.YoutubeDL import YoutubeDL
import itertools

def test_single_format_selector_all():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('all')
    formats = [{'ext': 'mp4'}, {'ext': 'webm'}]
    result = list(selector(formats))
    assert result == formats

def test_single_format_selector_extension():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('mp4')
    formats = [{'ext': 'mp4'}, {'ext': 'webm'}]
    result = list(selector(formats))
    assert result == [{'ext': 'mp4'}]

def test_single_format_selector_best():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('best')
    formats = [{'ext': 'mp4', 'vcodec': 'h264', 'acodec': 'aac'},
                {'ext': 'webm', 'vcodec': 'vp9', 'acodec': None}]
    result = list(selector(formats))
    assert result == [{'ext': 'webm', 'vcodec': 'vp9', 'acodec': None}]

def test_single_format_selector_worst():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('worst')
    formats = [{'ext': 'mp4', 'vcodec': 'h264', 'acodec': 'aac'},
                {'ext': 'webm', 'vcodec': 'vp9', 'acodec': None}]
    result = list(selector(formats))
    assert result == [{'ext': 'mp4', 'vcodec': 'h264', 'acodec': 'aac'}]






def test_single_format_selector_invalid_format_id():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('invalid_id')
    formats = [{'format_id': '1'}, {'format_id': '2'}]
    result = list(selector(formats))
    assert result == []
