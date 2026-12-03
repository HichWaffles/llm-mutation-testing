import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from youtube_dl.utils import sanitize_url
import itertools
import random

@pytest.fixture
def ydl():
    return YoutubeDL()


def test_process_ie_result_invalid_result_type(ydl):
    with pytest.raises(Exception, match='Invalid result type'):
        ydl.process_ie_result({'_type': 'invalid'})

# Add more tests for other cases as needed
