import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from youtube_dl.utils import sanitize_url
import itertools
import random








def test_process_ie_result_playlistitems_non_integer():
    ydl = YoutubeDL()
    ie_result = {'extractor': 'test', 'entries': [{'id': '1'}, {'id': '2'}]}
    with pytest.raises(TypeError):
        ydl.process_ie_result(ie_result, download=False, playlistitems=[1.5])

def test_process_ie_result_playlistitems_string():
    ydl = YoutubeDL()
    ie_result = {'extractor': 'test', 'entries': [{'id': '1'}, {'id': '2'}]}
    with pytest.raises(TypeError):
        ydl.process_ie_result(ie_result, download=False, playlistitems=['1'])
