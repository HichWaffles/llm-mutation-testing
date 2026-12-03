import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import patch
import time
import re
import string
import random
import os

def test_prepare_filename_mutant_M174():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 'Test', 'ext': 'mp4'}
    with patch.object(ydl, '_num_downloads', 0):
        filename = ydl.prepare_filename(info_dict)
        assert filename == 'Test.mp4'



