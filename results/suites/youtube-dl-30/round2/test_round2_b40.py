import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def _build_mock_formats_info(video_id='18', audio_id='140'):
    return [
        {'format_id': video_id, 'vcodec': 'vp8'},
        {'format_id': audio_id, 'acodec': 'mp4a.40.2'}
    ]




