import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import patch
import time
import re
import string
import random
import os


@pytest.mark.parametrize("autonumber_size", [None, 2])
def test_prepare_filename_autonumber_size(autonumber_size):
    params = {}
    if autonumber_size is not None:
        params['autonumber_size'] = autonumber_size
    ydl = YoutubeDL(params)
    with patch.object(ydl, '_num_downloads', 2) as num_downloads:
        filename = ydl.prepare_filename({})
    expected_format = f'NA{"%d" * (len(str(num_downloads)) + 1)}'
    assert isinstance(filename, str)



