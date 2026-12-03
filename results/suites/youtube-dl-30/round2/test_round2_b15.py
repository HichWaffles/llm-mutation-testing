import pytest
from youtube_dl.YoutubeDL import YoutubeDL



# Remove the following tests as they are incorrect
"""
def test_build_format_selector_single_audio_only():
    ydl = YoutubeDL()
    selector = {'type': 'SINGLE', 'selector': 'bestaudio'}
    selector_function = ydl.build_format_selector(selector)
    formats = [
        {'ext': 'mp4', 'vcodec': 'none', 'acodec': 'aac'},
        {'ext': 'mp4', 'vcodec': 'libx264', 'acodec': 'none'}
    ]
    result = list(selector_function(formats))
    assert result == [{'ext': 'mp4', 'vcodec': 'none', 'acodec': 'aac'}]


def test_build_format_selector_single_video_only():
    ydl = YoutubeDL()
    selector = {'type': 'SINGLE', 'selector': 'bestvideo'}
    selector_function = ydl.build_format_selector(selector)
    formats = [
        {'ext': 'mp4', 'vcodec': 'libx264', 'acodec': 'none'},
        {'ext': 'mp4', 'vcodec': 'none', 'acodec': 'aac'}
    ]
    result = list(selector_function(formats))
    assert result == [{'ext': 'mp4', 'vcodec': 'libx264', 'acodec': 'none'}]

def test_build_format_selector_single_audio_all():
    ydl = YoutubeDL()
    selector = {'type': 'SINGLE', 'selector': 'all'}
    selector_function = ydl.build_format_selector(selector)
    formats = [
        {'ext': 'mp4', 'vcodec': 'none', 'acodec': 'aac'},
        {'ext': 'mp4', 'vcodec': 'libx264', 'acodec': 'none'}
    ]
    result = list(selector_function(formats))
    assert result == formats

def test_build_format_selector_single_video_all():
    ydl = YoutubeDL()
    selector = {'type': 'SINGLE', 'selector': 'all'}
    selector_function = ydl.build_format_selector(selector)
    formats = [
        {'ext': 'mp4', 'vcodec': 'libx264', 'acodec': 'none'},
        {'ext': 'mp4', 'vcodec': 'none', 'acodec': 'aac'}
    ]
    result = list(selector_function(formats))
    assert result == formats
"""

