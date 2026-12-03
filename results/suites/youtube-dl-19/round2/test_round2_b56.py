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




def test_prepare_filename_with_missing_field():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 'Test', 'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test.mp4'

def test_prepare_filename_with_invalid_format():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 'Test', 'ext': 'mp4', 'invalid_field': 123}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test.mp4'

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

def test_prepare_filename_with_empty_ext():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 'Test'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test.NA'

def test_prepare_filename_with_non_string_title():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 123, 'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == '123.mp4'

def test_prepare_filename_with_non_string_ext():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 'Test', 'ext': 123}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test.123'



def test_prepare_filename_with_non_numeric_invalid_field():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 'Test', 'ext': 'mp4', 'invalid_field': 'abc'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test.mp4'

def test_prepare_filename_with_non_string_special_characters():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 'Test!@#', 'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test!@#.mp4'

def test_prepare_filename_with_non_string_empty_title():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'NA.mp4'

def test_prepare_filename_with_non_string_empty_ext():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 'Test'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test.NA'



def test_prepare_filename_with_non_string_non_numeric_invalid_field():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 'Test', 'ext': 'mp4', 'invalid_field': 'abc'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test.mp4'

def test_prepare_filename_with_non_string_non_string_special_characters():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 'Test!@#', 'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'Test!@#.mp4'
