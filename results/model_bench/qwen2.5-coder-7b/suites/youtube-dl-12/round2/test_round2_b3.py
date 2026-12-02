import pytest
from youtube_dl.YoutubeDL import YoutubeDL
import operator


def _parse_filesize(value):
    # Mock implementation of parse_filesize for testing purposes
    if value.endswith('B'):
        return int(value[:-1])
    elif 'i' in value:
        prefixes = {
            'Ki': 1024,
            'Mi': 1024**2,
            'Gi': 1024**3,
            'Ti': 1024**4,
            'Pi': 1024**5,
            'Ei': 1024**6,
            'Zi': 1024**7,
            'Yi': 1024**8,
        }
        prefix = next((k for k, v in prefixes.items() if value.endswith(k)), None)
        base_value = float(value.rstrip(prefix))
        return int(base_value * (v / 1024))
    else:
        suffixes = {
            'K': 1000,
            'M': 1000**2,
            'G': 1000**3,
            'T': 1000**4,
            'P': 1000**5,
            'E': 1000**6,
            'Z': 1000**7,
            'Y': 1000**8,
        }
        suffix = next((k for k, v in suffixes.items() if value[-len(k):] == k), None)
        base_value = float(value[:-len(suffix)])
        return int(base_value * v)




def test_build_format_filter_invalid_str_none_inclusive():
    ydl = YoutubeDL()
    with pytest.raises(ValueError) as excinfo:
        ydl._build_format_filter('acodec^=mp3?')
    assert 'Invalid filter specification' in str(excinfo.value)




