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
    info_dict = {'title': 'Test', 'ext': 'mp4', 'width': 1920}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test.mp4'




def test_prepare_filename_with_restricted_filenames():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s', 'restrictfilenames': True})
    info_dict = {'title': 'Test/Title', 'ext': 'mp4', 'width': 1920}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test_Title.mp4'

def test_prepare_filename_with_missing_fields():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'ext': 'mp4', 'width': 1920}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'NA.mp4'

def test_prepare_filename_with_encoding_issues():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 'Test', 'ext': 'mp4', 'width': 1920}
    with patch('youtube_dl.utils.preferredencoding', return_value='utf-8'):
        filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test.mp4'

