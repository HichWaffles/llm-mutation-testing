import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from youtube_dl.utils import sanitize_url
import itertools
import random

@pytest.fixture
def ydl():
    return YoutubeDL()



def test_process_ie_result_url_transparent_with_none_info(ydl, monkeypatch):
    ie_result = {
        '_type': 'url_transparent',
        'url': 'http://example.com',
        'id': '12345',
        'extractor': 'ExampleIE',  # Replace 'Example' with 'ExampleIE'
        'extractor_key': 'Example',
        'ie_key': 'Example',
    }
    
    def mock_extract_info(*args, **kwargs):
        return None

    monkeypatch.setattr('youtube_dl.YoutubeDL.extract_info', mock_extract_info)
    
    ydl.get_info_extractor = lambda key: type(key + 'IE')()

    result = ydl.process_ie_result(ie_result)
    assert result is None
