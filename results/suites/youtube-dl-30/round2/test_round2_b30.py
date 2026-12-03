import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def _build_formats_info():
    return [
        {'format_id': '18', 'ext': 'mp4', 'vcodec': 'vp8', 'fps': 30},
        {'format_id': '140', 'ext': 'm4a', 'acodec': 'aac', 'abr': 128000}
    ]



