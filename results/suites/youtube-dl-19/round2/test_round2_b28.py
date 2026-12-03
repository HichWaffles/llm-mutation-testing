import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import patch
import time
import re
import string
import random
import os

def test_prepare_filename_normal():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 'Test', 'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test.mp4'






def test_prepare_filename_with_restricted_filenames():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s', 'restrictfilenames': True})
    info_dict = {'title': 'Test/Invalid', 'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test_Invalid.mp4'

def test_prepare_filename_with_windows_encoding():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 'Test', 'ext': 'mp4'}
    with patch('youtube_dl.utils.preferredencoding', return_value='cp1252'):
        filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test.mp4'
