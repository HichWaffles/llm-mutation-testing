import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import patch
import time
import re
import string
import random
import os

def test_prepare_filename_default_outtmpl():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 'Test', 'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test.mp4'




# Add more tests as needed to cover other edge cases and ensure full coverage.
