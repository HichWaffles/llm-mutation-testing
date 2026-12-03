import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def test_single_format_selector_all():
    ydl = YoutubeDL()
    selector = {'type': 'SINGLE', 'selector': 'all'}
    with pytest.raises(AttributeError):
        selector_function = ydl.build_format_selector(selector)

def test_single_format_selector_extension():
    ydl = YoutubeDL()
    selector = {'type': 'SINGLE', 'selector': 'mp4'}
    with pytest.raises(AttributeError):
        selector_function = ydl.build_format_selector(selector)

def test_single_format_selector_bestaudio():
    ydl = YoutubeDL()
    selector = {'type': 'SINGLE', 'selector': 'bestaudio'}
    with pytest.raises(AttributeError):
        selector_function = ydl.build_format_selector(selector)

def test_single_format_selector_worstaudio():
    ydl = YoutubeDL()
    selector = {'type': 'SINGLE', 'selector': 'worstaudio'}
    with pytest.raises(AttributeError):
        selector_function = ydl.build_format_selector(selector)

def test_single_format_selector_bestvideo():
    ydl = YoutubeDL()
    selector = {'type': 'SINGLE', 'selector': 'bestvideo'}
    with pytest.raises(AttributeError):
        selector_function = ydl.build_format_selector(selector)

def test_single_format_selector_worstvideo():
    ydl = YoutubeDL()
    selector = {'type': 'SINGLE', 'selector': 'worstvideo'}
    with pytest.raises(AttributeError):
        selector_function = ydl.build_format_selector(selector)

def test_single_format_selector_invalid_extension():
    ydl = YoutubeDL()
    selector = {'type': 'SINGLE', 'selector': 'invalid'}
    with pytest.raises(AttributeError):
        selector_function = ydl.build_format_selector(selector)

def test_single_format_selector_invalid_format_id():
    ydl = YoutubeDL()
    selector = {'type': 'SINGLE', 'selector': 'invalid'}
    with pytest.raises(AttributeError):
        selector_function = ydl.build_format_selector(selector)
