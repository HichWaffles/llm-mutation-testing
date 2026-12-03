import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from youtube_dl.utils import sanitize_url
import json

# Test for mutant M21: Change 'url' to 'XXurlXX'
def test_process_ie_result_url_transparent_with_none_info_m21():
    ydl = YoutubeDL()
    ie_result = {'_type': 'XXurlXX', 'url': 'http://example.com'}
    with pytest.raises(Exception) as exc_info:
        ydl.process_ie_result(ie_result, download=True)
    assert str(exc_info.value) == 'Invalid result type: XXurlXX'

# Test for mutant M22: Change 'url' to 'URL'
def test_process_ie_result_url_transparent_with_none_info_m22():
    ydl = YoutubeDL()
    ie_result = {'_type': 'URL', 'url': 'http://example.com'}
    with pytest.raises(Exception) as exc_info:
        ydl.process_ie_result(ie_result, download=True)
    assert str(exc_info.value) == 'Invalid result type: URL'

# Test for mutant M23: Change 'ie_result['url']' to None

# Test for mutant M24: Change 'download' to None

# Test for mutant M25: Change 'ie_key=ie_result.get('ie_key')' to 'ie_key=None'

# Test for mutant M26: Change 'extra_info=extra_info' to 'extra_info=None'

# Test for mutant M27: Change 'return self.extract_info(ie_result['url'], download, ie_key=ie_result.get('ie_key'), extra_info=extra_info)' to 'return self.extract_info(download, download, ie_key=None, extra_info=None)'

# Test for mutant M28: Remove 'download'

# Test for mutant M29: Remove 'ie_key=ie_result.get('ie_key')'

# Test for mutant M30: Remove 'extra_info=extra_info'
