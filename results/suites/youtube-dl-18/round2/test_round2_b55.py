import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from youtube_dl.utils import sanitize_url
import itertools
import random






def test_process_ie_result_playlist_index_with_negative_large_range():
    ydl = YoutubeDL()
    ie_result = {
        'id': 'test_playlist',
        'title': 'Test Playlist',
        'extractor': 'test_extractor',
        'webpage_url': 'http://example.com',
        'extractor_key': 'test_key',
        'entries': [{'id': 'video1'}, {'id': 'video2'}]
    }
