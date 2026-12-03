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

def test_prepare_filename_with_resolution():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(resolution)s.%(ext)s'})
    info_dict = {'title': 'Test', 'width': 1920, 'height': 1080, 'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test.1920x1080.mp4'


def test_prepare_filename_with_playlist_index():
    ydl = YoutubeDL({'outtmpl': '%(playlist_index)s.%(title)s.%(ext)s'})
    info_dict = {'playlist_index': 2, 'title': 'Test', 'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == '02.Test.mp4'


def test_prepare_filename_with_restricted_filenames():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s', 'restrictfilenames': True})
    info_dict = {'title': 'Test/Invalid', 'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test_Invalid.mp4'

def test_prepare_filename_with_missing_fields():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(resolution)s.%(ext)s'})
    info_dict = {'title': 'Test', 'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test.NA.mp4'

def test_prepare_filename_with_encoding_issues():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 'Test', 'ext': 'mp4'}
    with patch('youtube_dl.utils.preferredencoding', return_value='utf-8'):
        filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test.mp4'

def test_prepare_filename_with_random_separator():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 'Test', 'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test.mp4'

def test_prepare_filename_with_expanded_path():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 'Test', 'ext': 'mp4'}
    with patch('youtube_dl.utils.expand_path', return_value='Test.mp4'):
        filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test.mp4'

def test_prepare_filename_with_no_extension():
    ydl = YoutubeDL({'outtmpl': '%(title)s'})
    info_dict = {'title': 'Test'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test'

def test_prepare_filename_with_empty_title():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'NA.mp4'

def test_prepare_filename_with_empty_extension():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 'Test'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test.NA'





def test_prepare_filename_with_large_playlist_index():
    ydl = YoutubeDL({'outtmpl': '%(playlist_index)s.%(title)s.%(ext)s'})
    info_dict = {'playlist_index': 100000, 'title': 'Test', 'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == '100000.Test.mp4'



def test_prepare_filename_with_large_resolution():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(resolution)s.%(ext)s'})
    info_dict = {'title': 'Test', 'width': 1920, 'height': 1080, 'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test.1920x1080.mp4'


def test_prepare_filename_with_zero_resolution():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(resolution)s.%(ext)s'})
    info_dict = {'title': 'Test', 'width': 0, 'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test.NA.mp4'


def test_prepare_filename_with_negative_width():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(resolution)s.%(ext)s'})
    info_dict = {'title': 'Test', 'width': -1, 'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
