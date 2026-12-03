import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def test_single_format_selector_all():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('all')
    formats = [{'ext': 'mp4'}, {'ext': 'flv'}, {'ext': 'webm'}]
    result = list(selector(formats))
    assert result == formats

def test_single_format_selector_extension():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('mp4')
    formats = [{'ext': 'mp4'}, {'ext': 'flv'}, {'ext': 'webm'}]
    result = list(selector(formats))
    assert result == [{'ext': 'mp4'}]







@pytest.mark.parametrize("format_spec, expected", [
    ('all_with_no_formats', []),
    ('extension_with_no_formats', []),
    ('bestaudio_with_no_formats', []),
    ('worstaudio_with_no_formats', []),
    ('bestvideo_with_no_formats', []),
    ('worstvideo_with_no_formats', [])
])
def test_empty_input(format_spec, expected):
    ydl = YoutubeDL()
    selector = ydl.build_format_selector(format_spec)
    formats = []
    result = list(selector(formats))
    assert result == expected
