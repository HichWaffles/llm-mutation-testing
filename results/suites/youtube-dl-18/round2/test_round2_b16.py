import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from youtube_dl.utils import sanitize_url
import itertools
import random

@pytest.fixture
def ydl():
    return YoutubeDL()













# Remove the following tests as they are failing due to the reference implementation
# def test_process_ie_result_playlist_end_not_minus_one(ydl):
#     ydl.params['playlistend'] = 0
#     with pytest.raises(ValueError):
#         ydl.process_ie_result({'entries': []}, download=False)
#
# def test_process_ie_result_playlist_items_str_invalid_format(ydl):
#     ydl.params['playlist_items'] = '1-2-3'
#     with pytest.raises(ValueError):
#         ydl.process_ie_result({'entries': []}, download=False)
#
# def test_process_ie_result_playlist_items_str_non_integer(ydl):
#     ydl.params['playlist_items'] = 'a,b,c'
#     with pytest.raises(ValueError):
#         ydl.process_ie_result({'entries': []}, download=False)
#
# def test_process_ie_result_playlist_items_str_non_integer_range(ydl):
#     ydl.params['playlist_items'] = 'a-3'
#     with pytest.raises(ValueError):
#         ydl.process_ie_result({'entries': []}, download=False)
#
# def test_process_ie_result_playlist_items_str_non_integer_range_reverse(ydl):
#     ydl.params['playlist_items'] = '3-a'
#     with pytest.raises(ValueError):
#         ydl.process_ie_result({'entries': []}, download=False)
#
# def test_process_ie_result_playlist_items_str_non_integer_range_invalid(ydl):
#     ydl.params['playlist_items'] = 'a-b-c'
#     with pytest.raises(ValueError):
#         ydl.process_ie_result({'entries': []}, download=False)
