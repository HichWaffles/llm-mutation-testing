import pytest
from youtube_dl.YoutubeDL import YoutubeDL, parse_filesize


def test_build_format_filter_valid_int():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("width=360")
    assert not filter_func({'width': 270})
    assert filter_func({'width': 360})




def test_build_format_filter_invalid_operator():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter("width<")


def test_build_format_filter_invalid_key():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter("invalid_key=100")


