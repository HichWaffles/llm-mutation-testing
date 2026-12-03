import pytest
from youtube_dl.YoutubeDL import YoutubeDL



def test_build_format_selector_group_no_audio():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('(bestaudio/bestvideo)')
    formats = [
        {'format_id': '137', 'vcodec': 'h264', 'acodec': 'none'}
    ]
    selected_formats = list(selector(formats))
    assert selected_formats == [{'format_id': '137', 'vcodec': 'h264', 'acodec': 'none'}]



def test_build_format_selector_group_with_empty_group():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('()')
    formats = [
        {'format_id': '18', 'vcodec': 'vp8', 'acodec': 'opus'},
        {'format_id': '137', 'vcodec': 'h264', 'acodec': 'none'},
        {'format_id': '140', 'vcodec': 'none', 'acodec': 'aac'}
    ]
    selected_formats = list(selector(formats))
    assert selected_formats == []

def test_build_format_selector_group_with_single_format_no_audio():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('(bestaudio/bestvideo)')
    formats = [
        {'format_id': '137', 'vcodec': 'h264', 'acodec': 'none'}
    ]
    selected_formats = list(selector(formats))
    assert selected_formats == [{'format_id': '137', 'vcodec': 'h264', 'acodec': 'none'}]

