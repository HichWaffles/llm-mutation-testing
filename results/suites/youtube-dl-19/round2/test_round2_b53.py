import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import patch
import time
import re
import string
import random
import os

class TestYoutubeDLPrepareFilename:
    def test_prepare_filename_normal(self):
        ydl = YoutubeDL({'outtmpl': '%(id)s.%(ext)s'})
        info_dict = {'id': 'test', 'ext': 'mp4'}
        filename = ydl.prepare_filename(info_dict)
        assert filename == 'test.mp4'





