import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def test_single_format_selector_all():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('all')
    formats = [{'ext': 'mp4'}, {'ext': 'webm'}]
    result = list(selector(formats))
    assert result == [{'ext': 'mp4'}, {'ext': 'webm'}]

def test_single_format_selector_best_audio_only():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('bestaudio')
    formats = [{'acodec': None}, {'vcodec': 'none', 'format_id': 'audio-only'}]
    result = list(selector(formats))
    assert result == [{'vcodec': 'none', 'format_id': 'audio-only'}]

def test_single_format_selector_worst_audio_only():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('worstaudio')
    formats = [{'acodec': None}, {'vcodec': 'none', 'format_id': 'audio-only'}]
    result = list(selector(formats))
    assert result == [{'vcodec': 'none', 'format_id': 'audio-only'}]

def test_single_format_selector_best_video_only():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('bestvideo')
    formats = [{'acodec': 'none', 'format_id': 'video-only'}, {'vcodec': None}]
    result = list(selector(formats))
    assert result == [{'acodec': 'none', 'format_id': 'video-only'}]

def test_single_format_selector_worst_video_only():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('worstvideo')
    formats = [{'acodec': 'none', 'format_id': 'video-only'}, {'vcodec': None}]
    result = list(selector(formats))
    assert result == [{'acodec': 'none', 'format_id': 'video-only'}]

def test_single_format_selector_extension_with_multiple_formats():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('mp4')
    formats = [
        {'ext': 'mp4'},
        {'ext': 'webm'}
    ]
    result = list(selector(formats))
    assert result == [{'ext': 'mp4'}], "Expected format with ext='mp4'"




# Additional tests can be added here if needed
