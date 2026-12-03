import pytest
import io
import tokenize
from youtube_dl.YoutubeDL import YoutubeDL

def test_build_format_selector_single_audio():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('bestaudio')
    formats = [
        {'format_id': '140', 'vcodec': 'none', 'acodec': 'mp4a.40.2'},
        {'format_id': '141', 'vcodec': 'none', 'acodec': 'mp4a.40.2'}
    ]
    expected = [{'format_id': '141', 'vcodec': 'none', 'acodec': 'mp4a.40.2'}]
    assert list(selector(formats)) == expected

def test_build_format_selector_single_video():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('bestvideo')
    formats = [
        {'format_id': '22', 'vcodec': 'h264', 'acodec': 'none'},
        {'format_id': '137', 'vcodec': 'h264', 'acodec': 'none'}
    ]
    expected = [{'format_id': '137', 'vcodec': 'h264', 'acodec': 'none'}]
    assert list(selector(formats)) == expected

def test_build_format_selector_single_audio_only():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('bestaudio')
    formats = [
        {'format_id': '140', 'vcodec': 'none', 'acodec': 'mp4a.40.2'}
    ]
    expected = [{'format_id': '140', 'vcodec': 'none', 'acodec': 'mp4a.40.2'}]
    assert list(selector(formats)) == expected

def test_build_format_selector_single_video_only():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('bestvideo')
    formats = [
        {'format_id': '22', 'vcodec': 'h264', 'acodec': 'none'}
    ]
    expected = [{'format_id': '22', 'vcodec': 'h264', 'acodec': 'none'}]
    assert list(selector(formats)) == expected

def test_build_format_selector_single_audio_all():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('all')
    formats = [
        {'format_id': '140', 'vcodec': 'none', 'acodec': 'mp4a.40.2'},
        {'format_id': '141', 'vcodec': 'none', 'acodec': 'mp4a.40.2'}
    ]
    expected = [
        {'format_id': '140', 'vcodec': 'none', 'acodec': 'mp4a.40.2'},
        {'format_id': '141', 'vcodec': 'none', 'acodec': 'mp4a.40.2'}
    ]
    assert list(selector(formats)) == expected

def test_build_format_selector_single_video_all():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('all')
    formats = [
        {'format_id': '22', 'vcodec': 'h264', 'acodec': 'none'},
        {'format_id': '137', 'vcodec': 'h264', 'acodec': 'none'}
    ]
    expected = [
        {'format_id': '22', 'vcodec': 'h264', 'acodec': 'none'},
        {'format_id': '137', 'vcodec': 'h264', 'acodec': 'none'}
    ]
    assert list(selector(formats)) == expected


