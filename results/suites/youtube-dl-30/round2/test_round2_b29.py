import pytest
import io
import tokenize
from youtube_dl.YoutubeDL import YoutubeDL







def test_build_format_selector_merge_resolution_case_insensitivity_fail6():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('merge[height=720]')
    formats_info = [
        {'format_id': '18', 'ext': 'mp4', 'height': 720, 'vcodec': 'libx264'},
        {'format_id': '140', 'ext': 'm4a', 'abr': 128000}
    ]
    result = selector(formats_info)
