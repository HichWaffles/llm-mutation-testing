import pytest
from youtube_dl.YoutubeDL import YoutubeDL
import operator


def test_build_format_filter_valid_keys():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter('width>100')
    assert filter_func({'width': 150}) is True
    assert filter_func({'width': 50}) is False




def test_build_format_filter_invalid_value():
    with pytest.raises(ValueError) as excinfo:
        _ = YoutubeDL()._build_format_filter('width=abc')






@pytest.mark.parametrize("filter_spec", [
    "ext?=MP4",
    "vcodec?!=libx264",
    "container?=matroska"
])
def test_build_format_filter_str_operator_none_inclusive(filter_spec):
    with pytest.raises(ValueError) as excinfo:
        _ = YoutubeDL()._build_format_filter(filter_spec)


@pytest.mark.parametrize("filter_spec", [
    "ext=mp4?",
    "vcodec=aac?",
    "protocol=hls?"
])
def test_build_format_filter_str_operator_case_insensitive(filter_spec):
    with pytest.raises(ValueError) as excinfo:
        _ = YoutubeDL()._build_format_filter(filter_spec)
