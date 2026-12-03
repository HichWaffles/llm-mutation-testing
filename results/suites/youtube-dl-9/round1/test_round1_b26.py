import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def build_mock_ydl():
    return YoutubeDL(params={'merge_output_format': None})


