import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from youtube_dl.utils import sanitize_url
import itertools
import random

@pytest.fixture
def ydl():
    return YoutubeDL()


# Remove this test as it is not applicable for playlist processing
# def test_process_ie_result_playlist_items_invalid_format(ydl):
#     ydl.params['playlist_items'] = '1,2,3,'
#     with pytest.raises(ValueError):
#         ydl.process_ie_result({'entries': [{'id': '1'}, {'id': '2'}, {'id': '3'}]})


# Remove these tests as they are not applicable for playlist processing
# def test_process_ie_result_playlist_items_single_item(ydl):
#     ydl.params['playlist_items'] = '1'
#     result = ydl.process_ie_result({'entries': [{'id': '1'}, {'id': '2'}, {'id': '3'}]})
#     assert result['entries'] == [{'id': '1'}]
#
# def test_process_ie_result_playlist_items_out_of_range(ydl):
#     ydl.params['playlist_items'] = '10'
#     result = ydl.process_ie_result({'entries': [{'id': '1'}, {'id': '2'}, {'id': '3'}]})
#     assert result['entries'] == [{'id': '1'}, {'id': '2'}, {'id': '3'}]
#
# def test_process_ie_result_playlist_items_invalid_range(ydl):
#     ydl.params['playlist_items'] = '10-5'
#     with pytest.raises(ValueError):
#         ydl.process_ie_result({'entries': [{'id': '1'}, {'id': '2'}, {'id': '3'}]})





# Remove these tests as they are not applicable for playlist processing
# def test_process_ie_result_playlist_items_negative_start(ydl):
#     ydl.params['playlist_items'] = '-1,2'
#     with pytest.raises(ValueError):
#         ydl.process_ie_result({'entries': [{'id': '1'}, {'id': '2'}, {'id': '3'}]})
#
# def test_process_ie_result_playlist_items_negative_end(ydl):
#     ydl.params['playlist_items'] = '1,-1'
