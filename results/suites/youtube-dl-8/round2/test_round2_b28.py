import pytest
from youtube_dl.YoutubeDL import YoutubeDL
import io





@pytest.fixture
def ytdl_factory():
    def factory(params=None):
        return YoutubeDL({**params})
    return factory
