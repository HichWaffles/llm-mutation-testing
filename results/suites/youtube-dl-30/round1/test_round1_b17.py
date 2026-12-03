import pytest
from youtube_dl.YoutubeDL import YoutubeDL


def test_build_format_selector_worstvideo():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('worstvideo')
    formats = [
        {'format_id': '1', 'vcodec': 'libx264', 'acodec': 'none'},
        {'format_id': '2', 'vcodec': 'none', 'acodec': 'aac'}
    ]
    selected = list(selector(formats))
    assert selected == [{'format_id': '1', 'vcodec': 'libx264', 'acodec': 'none'}]

