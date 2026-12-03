import pytest
from youtube_dl.YoutubeDL import YoutubeDL
import io
import tokenize
import itertools



def test_build_format_selector_merge_no_audio():
    ydl = YoutubeDL()
    formats = [
        {'format_id': '18', 'vcodec': 'libx264', 'acodec': 'none'}
    ]
    selector = ydl.build_format_selector('bestaudio+bestvideo')
    result = list(selector(formats))
    assert len(result) == 0

def test_build_format_selector_merge_no_video():
    ydl = YoutubeDL()
    formats = [
        {'format_id': '140', 'vcodec': 'none', 'acodec': 'aac'}
    ]
    selector = ydl.build_format_selector('bestaudio+bestvideo')
    result = list(selector(formats))
    assert len(result) == 0







