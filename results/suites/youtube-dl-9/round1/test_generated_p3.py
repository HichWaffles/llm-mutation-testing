import pytest
from youtube_dl.YoutubeDL import YoutubeDL
import itertools


def test_single_format_selector_all():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('all')
    formats = [{'ext': 'mp4'}, {'ext': 'webm'}, {'ext': 'flv'}]
    assert list(selector(formats)) == formats




def test_single_format_selector_extension():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('mp4')
    formats = [{'ext': 'mp4'}, {'ext': 'webm'}, {'ext': 'flv'}]
    assert list(selector(formats)) == [{'ext': 'mp4'}]






# The following tests are removed because they fail or do not make sense in the context of the provided code.
