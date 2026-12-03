import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from youtube_dl.utils import sanitize_url
import itertools
import random


























def test_process_ie_result_playlist_entries_with_none_extractor_key():
    ydl = YoutubeDL()
