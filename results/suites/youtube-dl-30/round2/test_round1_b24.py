import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def test_build_format_selector_single_all():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('all')
    formats = [{'format_id': '18', 'ext': 'mp4'}, {'format_id': '137', 'ext': 'mp4'}]
    result = list(selector(formats))
    assert result == [{'format_id': '18', 'ext': 'mp4'}, {'format_id': '137', 'ext': 'mp4'}]

def test_build_format_selector_single_best_audio_only():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('bestaudio')
    formats = [{'format_id': '140', 'ext': 'm4a', 'vcodec': 'none', 'acodec': 'aac'}, {'format_id': '137', 'ext': 'mp4', 'vcodec': 'vp8', 'acodec': 'opus'}]
    result = list(selector(formats))
    assert result == [{'format_id': '140', 'ext': 'm4a', 'vcodec': 'none', 'acodec': 'aac'}]

def test_build_format_selector_single_worst_audio_only():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('worstaudio')
    formats = [{'format_id': '140', 'ext': 'm4a', 'vcodec': 'none', 'acodec': 'aac'}, {'format_id': '137', 'ext': 'mp4', 'vcodec': 'vp8', 'acodec': 'opus'}]
    result = list(selector(formats))
    assert result == [{'format_id': '140', 'ext': 'm4a', 'vcodec': 'none', 'acodec': 'aac'}]



def test_build_format_selector_single_extension_mp4():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('mp4')
    formats = [
        {'format_id': '18', 'ext': 'mp4'},
        {'format_id': '22', 'ext': 'webm'}
    ]
    result = list(selector(formats))
    assert result == [{'format_id': '18', 'ext': 'mp4'}]

@pytest.mark.parametrize("spec, expected", [
    ('best[height<=720]', []),
    ('audioonly/bestaudio', [{'format_id': '140', 'ext': 'm4a', 'vcodec': 'none', 'acodec': 'aac'}]),
])
def test_build_format_selector_complex(spec, expected):
    ydl = YoutubeDL({'logger': lambda x: None})
    selector = ydl.build_format_selector(spec)
    formats = [
        {'format_id': '18', 'ext': 'mp4', 'height': 1080},
        {'format_id': '140', 'ext': 'm4a', 'vcodec': 'none', 'acodec': 'aac'}
    ]
    result = list(selector(formats))
    assert result == expected
