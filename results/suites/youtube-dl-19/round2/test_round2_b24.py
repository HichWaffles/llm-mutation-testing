import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import patch
import time
import re
import string
import random
import os

def test_prepare_filename_mutant_M170():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 'Test', 'ext': 'mp4'}
    with patch.object(YoutubeDL, '_num_downloads', 0):
        filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test.mp4'

def test_prepare_filename_mutant_M171():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 'Test', 'ext': 'mp4', 'width': 1920}
    with patch.object(YoutubeDL, '_num_downloads', 0):
        filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test.mp4'

def test_prepare_filename_mutant_M172():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 'Test', 'ext': 'mp4'}
    with patch.object(YoutubeDL, '_num_downloads', 0):
        filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test.mp4'

def test_prepare_filename_mutant_M173():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 'Test', 'ext': 'mp4', 'width': 1920}
    with patch.object(YoutubeDL, '_num_downloads', 0):
        filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test.mp4'
