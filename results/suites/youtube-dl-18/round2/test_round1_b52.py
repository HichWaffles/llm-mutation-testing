import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from youtube_dl.utils import sanitize_url

@pytest.fixture
def ydl():
    return YoutubeDL()














