import pytest
import io
import tokenize
from youtube_dl.YoutubeDL import YoutubeDL







def test_build_format_selector_merge_output_format_lowercase():
    ydl = YoutubeDL({'merge_output_format': 'mkv'})
    selector = {
        'type': 'MERGE',
        'selector': [
            {'type': 'SINGLE', 'format_id': 'mp4'},
            {'type': 'SINGLE', 'format_id': 'm4a'}
        ]
    }
