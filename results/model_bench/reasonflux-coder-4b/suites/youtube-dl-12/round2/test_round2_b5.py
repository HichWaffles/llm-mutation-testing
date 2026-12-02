import re
import operator
import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def test_invalid_filter_spec_message():
    with pytest.raises(ValueError, match=r'Invalid filter specification \'invalid\''):
        dl = YoutubeDL()
        dl._build_format_filter("invalid")
