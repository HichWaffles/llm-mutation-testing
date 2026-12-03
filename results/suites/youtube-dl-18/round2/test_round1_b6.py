import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from youtube_dl.utils import sanitize_url


# Test normal URL processing


# Test URL with extra_info


# Test video result processing without download flag
def test_process_video_result_no_download():
    class MockYoutubeDL(YoutubeDL):
        def process_video_result(self, *args, **kwargs):
            return args[0]

    ydl = MockYoutubeDL({'extract_flat': True})
    ie_result = {
        '_type': 'video',
        'id': 'test_id',
        'title': 'Test Title'
    }
    result = ydl.process_ie_result(ie_result, download=False)
    assert result['_type'] == 'video'
    assert result['id'] == 'test_id'
    assert result['title'] == 'Test Title'
