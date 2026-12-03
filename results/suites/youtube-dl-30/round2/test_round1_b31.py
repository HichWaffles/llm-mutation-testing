import pytest
from youtube_dl.YoutubeDL import YoutubeDL







def test_build_format_selector_single_best():
    ydl = YoutubeDL()
    selector = {'type': 'SINGLE', 'selector': 'best'}
