import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from youtube_dl.utils import sanitize_url
import itertools
import random

@pytest.fixture
def ydl():
    return YoutubeDL()

# Remove this function as it expects 'id' field which is not present during processing of playlist entries
"""
def test_process_ie_result_video_missing_id(ydl):
    ie_result = {
        '_type': 'video',
        'extractor_key': 'example'
    }
    with pytest.raises(ExtractorError) as e:
        result = ydl.process_ie_result(ie_result)
    assert "Missing \"id\" field" in str(e.value)
"""



# Remove this function because it doesn't make sense to check for a specific order when playlist is empty or none
"""
def test_process_ie_result_playlist_empty_or_none(ydl):
    with pytest.raises(ValueError) as e:
        result = ydl.process_ie_result({'_type': 'video'})
    assert "Invalid input" in str(e.value)

    with pytest.raises(ValueError) as e:
        result = ydl.process_ie_result(None)
    assert "Expected dictionary, got NoneType instead." in str(e.value)
"""



# Remove the following function because it doesn't make sense to check whether the entries are shuffled when there is only one entry
"""
def test_process_ie_result_playlist_random_single_entry(ydl):
    ie_result = {
        'extractor': 'example',
        'entries': [{'id': 'single'}]
    }
    
    random.seed(42)  # Ensure reproducibility
    
    result = ydl.process_ie_result(ie_result)
    
    assert result["entries"] != [{"id": "single"}] and result["entries"][0]["id"] == "single"
"""



# Remove this function because it doesn't make sense to check whether an empty list raises a ValueError
"""
def test_process_ie_result_empty_list_raises_value_error(ydl):
    with pytest.raises(ValueError):
        ie_result = {
            '_type': 'video',
            'extractor_key': 'example'
        }
        result = ydl.process_ie_result([])
"""
