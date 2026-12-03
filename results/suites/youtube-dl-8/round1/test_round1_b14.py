import pytest
from youtube_dl.YoutubeDL import YoutubeDL


def test_merge_selector_invalid():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector('best[ext=mp4]+audio[ext=aac](')

def test_merge_selector_missing_audio():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('best[ext=mp4]+audio[ext=aac]')
    formats = [{'ext': 'mp4'}]
    selected_formats = list(selector(formats))
    assert selected_formats == []


def test_merge_selector_invalid_operator():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector('best[ext=mp4]+audio[ext=aac]@')

