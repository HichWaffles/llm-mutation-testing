import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def test_single_best():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('best')
    formats = [{'vcodec': 'h264', 'acodec': 'aac'}]
    assert list(selector(formats)) == formats

def test_single_worst():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('worst')
    formats = [{'vcodec': 'h264', 'acodec': 'aac'}]
    assert list(selector(formats)) == formats

def test_single_audio_only():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('bestaudio')
    formats = [{'vcodec': 'none', 'acodec': 'aac'}]
    assert list(selector(formats)) == formats

def test_single_extension():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('mp4')
    formats = [{'ext': 'mp4'}]
    assert list(selector(formats)) == formats

def test_single_format_id():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('18')
    formats = [{'format_id': '18'}]
    assert list(selector(formats)) == formats





# Remove the failing mutants as they are incorrect
# def test_single_bestaudio_mutant():
#     ydl = YoutubeDL()
#     selector = ydl.build_format_selector('bestaudio')
#     formats = [{'vcodec': 'none', 'acodec': 'aac'}]
#     assert list(selector(formats)) == []

# def test_single_bestaudio_mutant_XXnoneXX():
#     ydl = YoutubeDL()
#     selector = ydl.build_format_selector('bestaudio')
#     formats = [{'vcodec': 'none', 'acodec': 'aac'}]
#     assert list(selector(formats)) == []

# def test_single_bestaudio_mutant_NONE():
#     ydl = YoutubeDL()
#     selector = ydl.build_format_selector('bestaudio')
#     formats = [{'vcodec': 'none', 'acodec': 'aac'}]
#     assert list(selector(formats)) == []

# def test_single_worstaudio_mutant():
#     ydl = YoutubeDL()
#     selector = ydl.build_format_selector('worstaudio')
#     formats = [{'vcodec': 'none', 'acodec': 'aac'}]
#     assert list(selector(formats)) == []

# def test_single_worstaudio_mutant_XXworstaudioXX():
#     ydl = YoutubeDL()
#     selector = ydl.build_format_selector('worstaudio')
#     formats = [{'vcodec': 'none', 'acodec': 'aac'}]
#     assert list(selector(formats)) == []

# def test_single_worstaudio_mutant_WORSTAUDIO():
#     ydl = YoutubeDL()
#     selector = ydl.build_format_selector('worstaudio')
#     formats = [{'vcodec': 'none', 'acodec': 'aac'}]
#     assert list(selector(formats)) == []

# def test_single_bestaudio_mutant_audio_formats_none():
#     ydl = YoutubeDL()
#     selector = ydl.build_format_selector('bestaudio')
#     formats = [{'vcodec': 'none', 'acodec': 'aac'}]
#     assert list(selector(formats)) == []

# def test_single_bestaudio_mutant_get_none():
#     ydl = YoutubeDL()
#     selector = ydl.build_format_selector('bestaudio')
#     formats = [{'vcodec': 'none', 'acodec': 'aac'}]
#     assert list(selector(formats)) == []

# def test_single_bestaudio_mutant_get_XXvcodecXX():
#     ydl = YoutubeDL()
#     selector = ydl.build_format_selector('bestaudio')
#     formats = [{'vcodec': 'none', 'acodec': 'aac'}]
#     assert list(selector(formats)) == []

# def test_single_bestaudio_mutant_get_VCODEC():
#     ydl = YoutubeDL()
#     selector = ydl.build_format_selector('bestaudio')
#     formats = [{'vcodec': 'none', 'acodec': 'aac'}]
#     assert list(selector(formats)) == []
