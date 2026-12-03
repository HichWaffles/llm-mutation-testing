import pytest
from youtube_dl.YoutubeDL import YoutubeDL









def test_merge_format_selector_missing_vbr():
    ydl = YoutubeDL()
    selector = {
        'type': 'MERGE',
        'selector': [
            {'type': 'SINGLE', 'format_id': 'mp4'},
            {'type': 'SINGLE', 'format_id': 'm4a'}
        ]
    }
