import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def test_single_best():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('best')
    formats = [
        {'format_id': '18', 'vcodec': 'libx264', 'acodec': 'aac'},
        {'format_id': '137', 'vcodec': 'none', 'acodec': 'none'}
    ]
    selected = list(selector(formats))
    assert selected == [{'format_id': '18', 'vcodec': 'libx264', 'acodec': 'aac'}]


def test_single_audio_only():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('bestaudio')
    formats = [
        {'format_id': '140', 'vcodec': 'none', 'acodec': 'mp4a.40.2'},
        {'format_id': '137', 'vcodec': 'libx264', 'acodec': 'aac'}
    ]
    selected = list(selector(formats))
    assert selected == [{'format_id': '140', 'vcodec': 'none', 'acodec': 'mp4a.40.2'}]

def test_single_extension():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('mp4')
    formats = [
        {'format_id': '18', 'vcodec': 'libx264', 'acodec': 'aac', 'ext': 'mp4'},
        {'format_id': '137', 'vcodec': 'none', 'acodec': 'none', 'ext': 'webm'}
    ]
    selected = list(selector(formats))
    assert selected == [{'format_id': '18', 'vcodec': 'libx264', 'acodec': 'aac', 'ext': 'mp4'}]

def test_single_format_id():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('18')
    formats = [
        {'format_id': '18', 'vcodec': 'libx264', 'acodec': 'aac'},
        {'format_id': '137', 'vcodec': 'none', 'acodec': 'none'}
    ]
    selected = list(selector(formats))
    assert selected == [{'format_id': '18', 'vcodec': 'libx264', 'acodec': 'aac'}]

@pytest.mark.parametrize("format_spec, expected", [
    ('invalid', []),
])
def test_single_invalid_format(format_spec, expected):
    ydl = YoutubeDL()
    selector = ydl.build_format_selector(format_spec)
    formats = [
        {'format_id': '18', 'vcodec': 'libx264', 'acodec': 'aac'},
        {'format_id': '137', 'vcodec': 'none', 'acodec': 'none'}
    ]
    selected = list(selector(formats))
    assert selected == expected
