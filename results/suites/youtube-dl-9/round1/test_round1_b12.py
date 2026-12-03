import pytest
from youtube_dl.YoutubeDL import YoutubeDL


def test_single_format_selector_all():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector("all")
    formats = [
        {"ext": "mp4", "format_id": "18"},
        {"ext": "webm", "format_id": "22"},
        {"ext": "flv", "format_id": "34"}
    ]
    selected_formats = list(selector(formats))
    assert len(selected_formats) == 3
    for fmt in formats:
        assert fmt in selected_formats



# Add more specific tests for other operators and syntax as needed
