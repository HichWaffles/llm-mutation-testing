import pytest
import io
import tokenize
from youtube_dl.YoutubeDL import YoutubeDL





def test_build_format_selector_invalid_filter():
    ydl = YoutubeDL()
    with pytest.raises(ValueError) as excinfo:
        ydl.build_format_selector('merge[1080p]')
    assert str(excinfo.value) == 'Invalid filter specification \'1080p\''















