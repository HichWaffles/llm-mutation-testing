import pytest
from youtube_dl.YoutubeDL import YoutubeDL


def test_build_format_selector_single_audio_only():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('bestaudio')
    formats = [
        {'vcodec': 'none', 'acodec': 'mp3'},
        {'vcodec': 'h264', 'acodec': 'aac'}
    ]
    expected = [{'vcodec': 'none', 'acodec': 'mp3'}]
    assert list(selector(formats)) == expected

def test_build_format_selector_single_video_only():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('bestvideo')
    formats = [
        {'vcodec': 'h264', 'acodec': 'none'},
        {'vcodec': 'none', 'acodec': 'aac'}
    ]
    expected = [{'vcodec': 'h264', 'acodec': 'none'}]
    assert list(selector(formats)) == expected

def test_build_format_selector_single_audio_all():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('bestaudio')
    formats = [
        {'vcodec': 'none', 'acodec': 'mp3'},
        {'vcodec': 'none', 'acodec': 'aac'}
    ]
    expected = [{'vcodec': 'none', 'acodec': 'aac'}]
    assert list(selector(formats)) == expected

def test_build_format_selector_single_video_all():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('bestvideo')
    formats = [
        {'vcodec': 'h264', 'acodec': 'none'},
        {'vcodec': 'none', 'acodec': 'aac'}
    ]
    expected = [{'vcodec': 'h264', 'acodec': 'none'}]
    assert list(selector(formats)) == expected


def test_build_format_selector_single_best():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('best')
    formats = [
        {'vcodec': 'h264', 'acodec': 'aac'},
        {'vcodec': 'none', 'acodec': 'mp3'}
    ]
    expected = [{'vcodec': 'h264', 'acodec': 'aac'}]
    assert list(selector(formats)) == expected


