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

def test_single_format_selector_best():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('best')
    formats = [{'ext': 'mp4', 'vcodec': 'h264', 'acodec': 'aac'}, {'ext': 'webm', 'vcodec': 'vp9', 'acodec': 'opus'}]
    result = list(selector(formats))
    assert result == [{'ext': 'webm', 'vcodec': 'vp9', 'acodec': 'opus'}]

def test_single_format_selector_worst():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('worst')
    formats = [{'ext': 'mp4', 'vcodec': 'h264', 'acodec': 'aac'}, {'ext': 'webm', 'vcodec': 'vp9', 'acodec': 'opus'}]
    result = list(selector(formats))
    assert result == [{'ext': 'mp4', 'vcodec': 'h264', 'acodec': 'aac'}]

def test_single_format_selector_bestaudio():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('bestaudio')
    formats = [{'ext': 'mp4', 'vcodec': 'none', 'acodec': 'aac'}, {'ext': 'webm', 'vcodec': 'none', 'acodec': 'opus'}]
    result = list(selector(formats))
    assert result == [{'ext': 'webm', 'vcodec': 'none', 'acodec': 'opus'}]

def test_single_format_selector_worstaudio():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('worstaudio')
    formats = [{'ext': 'mp4', 'vcodec': 'none', 'acodec': 'aac'}, {'ext': 'webm', 'vcodec': 'none', 'acodec': 'opus'}]
    result = list(selector(formats))
    assert result == [{'ext': 'mp4', 'vcodec': 'none', 'acodec': 'aac'}]

def test_single_format_selector_bestvideo():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('bestvideo')
    formats = [{'ext': 'mp4', 'vcodec': 'h264', 'acodec': 'none'}, {'ext': 'webm', 'vcodec': 'vp9', 'acodec': 'none'}]
    result = list(selector(formats))
    assert result == [{'ext': 'webm', 'vcodec': 'vp9', 'acodec': 'none'}]

def test_single_format_selector_worstvideo():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('worstvideo')
    formats = [{'ext': 'mp4', 'vcodec': 'h264', 'acodec': 'none'}, {'ext': 'webm', 'vcodec': 'vp9', 'acodec': 'none'}]
    result = list(selector(formats))
    assert result == [{'ext': 'mp4', 'vcodec': 'h264', 'acodec': 'none'}]

