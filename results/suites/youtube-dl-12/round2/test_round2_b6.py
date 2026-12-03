import pytest
from youtube_dl.YoutubeDL import YoutubeDL




@pytest.mark.parametrize("key", [
    'ext',
    'acodec',
    'vcodec',
    'container',
    'protocol',
    'format_id'
])
def test_build_format_filter_string_keys(key):
    ydl = YoutubeDL()
    for value in ['mp4']:
        filter_func = ydl._build_format_filter(f'{key}={value}')
        assert not filter_func({f"{key}": None})
        if key.startswith('^') or key.endswith('$'):
            assert filter_func({f"{key[1:]}": f"{value}"}) is False
            assert filter_func({f"{key[:-1]}": f"{value}"}) is True
        else:
            assert filter_func({f"{key}": f"{value}"}) is True
