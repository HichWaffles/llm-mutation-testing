import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def test_build_format_selector_pickfirst():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('PICKFIRST')
    assert selector.__name__ == 'selector_function'

def test_build_format_selector_merge():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('MERGE')
    assert selector.__name__ == 'selector_function'

def test_build_format_selector_single():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('SINGLE')
    assert selector.__name__ == 'selector_function'

def test_build_format_selector_group():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('GROUP')
    assert selector.__name__ == 'selector_function'




