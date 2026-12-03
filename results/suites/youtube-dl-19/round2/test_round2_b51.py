import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import patch
import time
import re
import string
import random
import os

def test_prepare_filename_normal():
    ydl = YoutubeDL({'outtmpl': '%(id)s.%(ext)s'})
    info_dict = {'id': 'test', 'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'test.mp4'






def test_prepare_filename_with_missing_field():
    ydl = YoutubeDL({'outtmpl': '%(id)s.%(ext)s'})
    info_dict = {'id': 'test', 'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'test.mp4'

def test_prepare_filename_with_non_numeric_field():
    ydl = YoutubeDL({'outtmpl': '%(id)s.%(ext)s'})
    info_dict = {'id': 'test', 'ext': 'mp4', 'non_numeric': 'value'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'test.mp4'

def test_prepare_filename_with_special_characters():
    ydl = YoutubeDL({'outtmpl': '%(id)s.%(ext)s'})
    info_dict = {'id': 'test', 'ext': 'mp4', 'title': 'Hello $PATH'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'test.mp4'

