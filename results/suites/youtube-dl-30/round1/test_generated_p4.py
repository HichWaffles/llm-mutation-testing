import pytest
from youtube_dl.YoutubeDL import YoutubeDL
import io
import itertools





def test_build_format_selector_merge_with_filters():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('bestaudio[abr>192k]+bestvideo')
    formats = [
        {'format_id': '18', 'vcodec': 'libx264', 'acodec': 'aac', 'abr': 128},
        {'format_id': '140', 'vcodec': 'none', 'acodec': 'mp4a.40.2'},
        {'format_id': '22', 'vcodec': 'libx264', 'acodec': 'aac', 'abr': 192}
    ]
    result = list(selector(formats))
    assert not result

# The original tests were incorrect and did not cover the expected behavior of the code.
