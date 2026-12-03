import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def syntax_error(message, start):
    raise SyntaxError(message, start)

class FormatSelector:
    def __init__(self, type, selector, filters):
        self.type = type
        self.selector = selector
        self.filters = filters

SINGLE = 'SINGLE'
PICKFIRST = 'PICKFIRST'
GROUP = 'GROUP'
MERGE = 'MERGE'









def test_build_selector_function_single_all():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('best')
    formats = [{'format_id': '18', 'vcodec': 'libx264', 'acodec': 'aac'}]
    selected_formats = list(selector(formats))
    assert selected_formats == [{'format_id': '18', 'vcodec': 'libx264', 'acodec': 'aac'}]

def test_build_selector_function_single_extension():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('mp4')
    formats = [{'format_id': '18', 'vcodec': 'libx264', 'acodec': 'aac', 'ext': 'mp4'}]
    selected_formats = list(selector(formats))
    assert selected_formats == [{'format_id': '18', 'vcodec': 'libx264', 'acodec': 'aac', 'ext': 'mp4'}]

def test_build_selector_function_group():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('best[ext=mp4]')
    formats = [{'format_id': '18', 'vcodec': 'libx264', 'acodec': 'aac', 'ext': 'mp4'}]
    selected_formats = list(selector(formats))
    assert selected_formats == [{'format_id': '18', 'vcodec': 'libx264', 'acodec': 'aac', 'ext': 'mp4'}]

