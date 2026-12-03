import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from youtube_dl.utils import sanitize_url, ExtractorError
import itertools
import random

def process_entry(entry):
    return entry.get('id')

@pytest.mark.parametrize("entries", [
    [{'id': '1'}],
    [{'id': '1'}, {'id': '2'}]
])
def test_process_video_result(entries):
    ydl = YoutubeDL()
    result = { '_type': 'video', 'extractor_key': 'example' }
    for i, e in enumerate(entries):
        result[f"ie{e['id']}"] = "url"
    
    with pytest.raises(ExtractorError) as excinfo:
        ydl.process_video_result(result)
    assert str(excinfo.value).startswith('Missing "id" field in extractor result')






