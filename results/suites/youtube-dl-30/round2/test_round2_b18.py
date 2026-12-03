import pytest
from youtube_dl.YoutubeDL import YoutubeDL







def test_build_format_selector_single_extension_mp4():
    ydl = YoutubeDL()
    selector = {'type': 'SINGLE', 'selector': 'mp4'}
