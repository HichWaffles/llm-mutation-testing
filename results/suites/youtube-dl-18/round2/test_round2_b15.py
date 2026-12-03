import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from youtube_dl.utils import sanitize_url
import itertools
import random

def test_process_ie_result_playliststart_nonnegative_numbers():
    params = {
        'playliststart': [None, '', 'abc', '-1', 0]
    }
    
    @pytest.mark.parametrize('playliststart', params['playliststart'])
    def _inner(playliststart):
        ydl_opts = {'playliststart': playliststart}
        ydl = YoutubeDL(ydl_opts)
        ie_result = {'entries': [{'id': str(i)} for i in range(3)]}
        
        with pytest.raises(Exception) as exc_info:
            result = ydl.process_ie_result(ie_result)

        assert "Invalid value" not in str(exc_info.value), f'Failed on {playliststart}'

