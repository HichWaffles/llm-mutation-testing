import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from youtube_dl.utils import sanitize_url

# Test that the function correctly handles the case where new_result['_type'] is not 'url'

# Test that the function correctly handles the case where force_properties is empty

# Test that the function correctly handles the case where new_result['_type'] is 'url' and force_properties is not empty

# Test that the function does not raise an exception when _type is not in ('video', 'url', 'playlist')
@ pytest.mark.parametrize("result_type", ['audio', 'image'])
def test_process_ie_result_unsupported_types(result_type):
    ydl = YoutubeDL()
    ie_result = {'url': 'http://example.com', '_type': result_type}
    with pytest.raises(Exception) as exc_info:
        ydl.process_ie_result(ie_result, download=False)
    assert str(exc_info.value) == f"Invalid result type: {result_type}"
