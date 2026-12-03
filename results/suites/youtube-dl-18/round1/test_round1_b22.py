import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from youtube_dl.utils import sanitize_url
import itertools
import random










def test_process_ie_result_playlist_items_with_range_and_single_item():
    ydl = YoutubeDL()
    ie_result = {
        'entries': [{'id': '1'}, {'id': '2'}, {'id': '3'}]
    }
    params = {'playlist_items': '1-2,3'}
