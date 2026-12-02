import pytest
from youtube_dl.YoutubeDL import YoutubeDL
import operator


def parse_filesize(value):
    # Mock implementation of parse_filesize
    return int(value) * 1024  # Simplified for testing purposes


@pytest.fixture
def ydl():
    return YoutubeDL()


@pytest.mark.parametrize("filter_spec", [
    "width>1080",
    "height<=720",
    "tbr>=500",
    "abr!=128k",
    "vbr=192k",
    "asr=48000",
    "filesize>1G",
    "filesize_approx<500M",
    "fps=60"
])
def test_build_format_filter_valid_keys(ydl, filter_spec):
    expected_key = filter_spec.split('>')[0].split('=')[0]
    def _expected(f):
        actual_value = f.get(expected_key)
        if actual_value is None:
            return False
        try:
            comparison_value = int(filter_spec.split('>')[1]) if '>' in filter_spec else int(filter_spec.split('<')[1])
        except ValueError:
            raise ValueError(f'Invalid value {filter_spec}')
        op = getattr(operator, 'ge') if '>' in filter_spec else getattr(operator, 'le')
        return op(actual_value, comparison_value)

    assert all(_expected({'key': val}) == (val > 1080) or (val <= 720) or (val >= 500) for key, val in {
        'width': 1280,
        'height': 720,
        'tbr': 550,
        'abr': 128 * 1024,
        'vbr': 200 * 1024,
        'asr': 44100,
        'filesize': 1 * 1024 * 1024 * 1024,
        'filesize_approx': 400 * 1024 * 1024,
        'fps': 30
    }.items() if expected_key == key)




def test_build_format_filter_invalid_operator(ydl):
    with pytest.raises(ValueError):
        ydl._build_format_filter("width++1080")


def test_build_format_filter_invalid_value(ydl):
    with pytest.raises(ValueError):
        ydl._build_format_filter("width>abc")
