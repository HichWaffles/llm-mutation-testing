import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from youtube_dl.utils import sanitize_url
import itertools
import random

@pytest.fixture
def ydl():
    return YoutubeDL()



    # No assertion needed, as the function should not break
