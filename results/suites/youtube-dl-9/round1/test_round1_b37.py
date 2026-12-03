import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def test_single_format_selector_extension():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('mp4')
    formats = [
        {'ext': 'mp4', 'format_id': '1'},
        {'ext': 'flv', 'format_id': '2'},
        {'ext': 'mp4', 'format_id': '3'}
    ]
    selected_formats = list(selector(formats))
    assert selected_formats == [{'ext': 'mp4', 'format_id': '3'}]

def test_single_format_selector_audio_only():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('bestaudio')
    formats = [
        {'ext': 'mp4', 'format_id': '1', 'vcodec': 'none', 'acodec': 'aac'},
        {'ext': 'mp4', 'format_id': '2', 'vcodec': 'libx264', 'acodec': 'aac'}
    ]
    selected_formats = list(selector(formats))
    assert selected_formats == [{'ext': 'mp4', 'format_id': '1', 'vcodec': 'none', 'acodec': 'aac'}]

def test_single_format_selector_video_only():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('bestvideo')
    formats = [
        {'ext': 'mp4', 'format_id': '1', 'vcodec': 'libx264', 'acodec': 'none'},
        {'ext': 'mp4', 'format_id': '2', 'vcodec': 'none', 'acodec': 'aac'}
    ]
    selected_formats = list(selector(formats))
    assert selected_formats == [{'ext': 'mp4', 'format_id': '1', 'vcodec': 'libx264', 'acodec': 'none'}]

def test_single_format_selector_all():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('all')
    formats = [
        {'ext': 'mp4', 'format_id': '1'},
        {'ext': 'flv', 'format_id': '2'},
        {'ext': 'mp4', 'format_id': '3'}
    ]
    selected_formats = list(selector(formats))
    assert selected_formats == [{'ext': 'mp4', 'format_id': '1'}, {'ext': 'flv', 'format_id': '2'}, {'ext': 'mp4', 'format_id': '3'}]

def test_single_format_selector_best():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('best')
    formats = [
        {'ext': 'mp4', 'format_id': '1', 'vcodec': 'libx264', 'acodec': 'aac'},
        {'ext': 'mp4', 'format_id': '2', 'vcodec': 'none', 'acodec': 'aac'}
    ]
    selected_formats = list(selector(formats))
    assert selected_formats[0]['format_id'] in ['1', '2']


def test_single_format_selector_bestaudio():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('bestaudio')
    formats = [
        {'ext': 'mp4', 'format_id': '1', 'vcodec': 'none', 'acodec': 'aac'},
        {'ext': 'mp4', 'format_id': '2', 'vcodec': 'none', 'acodec': 'mp3'}
    ]
    selected_formats = list(selector(formats))
    assert selected_formats[0]['format_id'] in ['1', '2']
