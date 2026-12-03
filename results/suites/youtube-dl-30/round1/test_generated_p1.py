import pytest
import io
import tokenize
from youtube_dl.YoutubeDL import YoutubeDL

def test_build_format_selector_single():
    ydl = YoutubeDL()
    result = ydl.build_format_selector("best")
    assert list(result([{'vcodec': 'none', 'acodec': 'none'}, {'vcodec': 'h264', 'acodec': 'aac'}])) == [{'vcodec': 'h264', 'acodec': 'aac'}]

def test_build_format_selector_pickfirst():
    ydl = YoutubeDL()
    result = ydl.build_format_selector("best/worst")
    assert list(result([{'vcodec': None, 'acodec': None}, {'vcodec': 'h264', 'acodec': 'aac'}])) == [{'vcodec': 'h264', 'acodec': 'aac'}]


