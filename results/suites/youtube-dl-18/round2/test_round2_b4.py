import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from youtube_dl.utils import sanitize_url
import json



def test_process_ie_result_url_transparent_with_extract_flat_true():
    ydl = YoutubeDL({'extract_flat': True})
    ie_result = {'_type': 'url_transparent', 'url': 'http://example.com'}
    result = ydl.process_ie_result(ie_result, download=False)
    assert result['url'] == 'http://example.com'









