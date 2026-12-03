import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def test_build_format_filter_invalid_operator():
    ydl = YoutubeDL()
    with pytest.raises(ValueError) as excinfo:
        ydl._build_format_filter("width<")
    assert "Invalid filter specification" in str(excinfo.value)



