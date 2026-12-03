import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from youtube_dl.utils import sanitize_url
import itertools
import random

@pytest.mark.parametrize("playlistitems, expected", [
    ([1, 2, 3], [1, 2, 3]),
    ([1, 3, 5], [1, 3, 5]),
    ([10, 20, 30], [10, 20, 30]),
    ([100, 200, 300], [100, 200, 300]),
    ([1000, 2000, 3000], [1000, 2000, 3000]),
    ([10000, 20000, 30000], [10000, 20000, 30000]),
    ([100000, 200000, 300000], [100000, 200000, 300000]),
    ([1000000, 2000000, 3000000], [1000000, 2000000, 3000000]),
    ([10000000, 20000000, 30000000], [10000000, 20000000, 30000000]),
    ([100000000, 200000000, 300000000], [100000000, 200000000, 300000000]),
])
def test_process_ie_result_playlistitems_with_range_and_single_item(playlistitems, expected):
    ydl_opts = {}
    ydl = YoutubeDL(ydl_opts)
    ie_result = {
        'extractor': 'test',
        'entries': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    }
    result = ydl.process_ie_result(ie_result, download=True, playlistitems=playlistitems)
    assert result['entries'] == expected

@pytest.mark.parametrize("playlistitems, expected", [
    ([1, 2, 3], [1, 2, 3]),
    ([1, 3, 5], [1, 3, 5]),
    ([10, 20, 30], [10, 20, 30]),
    ([100, 200, 300], [100, 200, 300]),
    ([1000, 2000, 3000], [1000, 2000, 3000]),
    ([10000, 20000, 30000], [10000, 20000, 30000]),
    ([100000, 200000, 300000], [100000, 200000, 300000]),
    ([1000000, 2000000, 3000000], [1000000, 2000000, 3000000]),
    ([10000000, 20000000, 30000000], [10000000, 20000000, 30000000]),
    ([100000000, 200000000, 300000000], [100000000, 200000000, 300000000]),
])
def test_process_ie_result_playlistitems_with_range_and_single_item(playlistitems, expected):
    ydl_opts = {}
    ydl = YoutubeDL(ydl_opts)
    ie_result = {
        'extractor': 'test',
        'entries': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    }
    result = ydl.process_ie_result(ie_result, download=True, playlistitems=playlistitems)
    assert result['entries'] == expected

@pytest.mark.parametrize("playlistitems, expected", [
    ([1, 2, 3], [1, 2, 3]),
    ([1, 3, 5], [1, 3, 5]),
    ([10, 20, 30], [10, 20, 30]),
    ([100, 200, 300], [100, 200, 300]),
    ([1000, 2000, 3000], [1000, 2000, 3000]),
    ([10000, 20000, 30000], [10000, 20000, 30000]),
    ([100000, 200000, 300000], [100000, 200000, 300000]),
    ([1000000, 2000000, 3000000], [1000000, 2000000, 3000000]),
    ([10000000, 20000000, 30000000], [10000000, 20000000, 30000000]),
    ([100000000, 200000000, 300000000], [100000000, 200000000, 300000000]),
])
def test_process_ie_result_playlistitems_with_range_and_single_item(playlistitems, expected):
    ydl_opts = {}
    ydl = YoutubeDL(ydl_opts)
    ie_result = {
        'extractor': 'test',
        'entries': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    }
    result = ydl.process_ie_result(ie_result, download=True, playlistitems=playlistitems)
    assert result['entries'] == expected

@pytest.mark.parametrize("playlistitems, expected", [
    ([1, 2, 3], [1, 2, 3]),
    ([1, 3, 5], [1, 3, 5]),
    ([10, 20, 30], [10, 20, 30]),
    ([100, 200, 300], [100, 200, 300]),
    ([1000, 2000, 3000], [1000, 2000, 3000]),
    ([10000, 20000, 30000], [10000, 20000, 30000]),
    ([100000, 200000, 300000], [100000, 200000, 300000]),
    ([1000000, 2000000, 3000000], [1000000, 2000000, 3000000]),
    ([10000000, 20000000, 30000000], [10000000, 20000000, 30000000]),
    ([100000000, 200000000, 300000000], [100000000, 200000000, 300000000]),
])
def test_process_ie_result_playlistitems_with_range_and_single_item(playlistitems, expected):
    ydl_opts = {}
    ydl = YoutubeDL(ydl_opts)
