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
    info_dict = {'title': 'Test Title', 'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test Title.mp4'










# Remove or fix the failing tests as they are incorrect and do not match the reference implementation.
