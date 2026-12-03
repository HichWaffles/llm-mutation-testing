import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import patch
import time
import re
import string
import random
import os









def test_prepare_filename_outtmpl():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 'test', 'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'test.mp4'


def test_prepare_filename_outtmpl_with_resolution():
    ydl = YoutubeDL({'outtmpl': '%(title)s-%(resolution)s.%(ext)s'})
    info_dict = {'title': 'test', 'ext': 'mp4', 'width': 1920, 'height': 1080}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'test-1920x1080.mp4'

def test_prepare_filename_outtmpl_with_resolution_height_only():
    ydl = YoutubeDL({'outtmpl': '%(title)s-%(resolution)s.%(ext)s'})
    info_dict = {'title': 'test', 'ext': 'mp4', 'height': 1080}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'test-1080p.mp4'





