import pytest
from youtube_dl.YoutubeDL import YoutubeDL


def test_build_format_selector_single_audio_only():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('bestaudio')
    formats = [
        {'vcodec': 'none', 'acodec': 'mp3'},
        {'vcodec': 'h264', 'acodec': 'aac'}
    ]
    result = list(selector(formats))
    assert result == [{'vcodec': 'none', 'acodec': 'mp3'}]
