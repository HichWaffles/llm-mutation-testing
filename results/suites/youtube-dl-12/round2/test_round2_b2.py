import pytest
from youtube_dl.YoutubeDL import YoutubeDL


@pytest.mark.parametrize("filter_spec", [
    ("width=-1"),
    ("height=None")
])
def test_build_format_filter_negative_values(filter_spec):
    ydl_opts = {}
    ydl = YoutubeDL(ydl_opts)
    
    with pytest.raises(ValueError):
        ydl._build_format_filter(filter_spec)

