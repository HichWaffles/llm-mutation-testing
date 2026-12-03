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






def test_prepare_filename_with_non_ascii_title():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': '测试', 'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == '测试.mp4'

def test_prepare_filename_with_special_characters():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 'Test!@#', 'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test!@#.mp4'

def test_prepare_filename_with_empty_title():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'NA.mp4'


