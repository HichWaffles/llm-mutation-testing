import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import patch
import time
import re
import string
import random
import os




def test_prepare_filename_default_values():
    ydl = YoutubeDL()
    info_dict = {'id': 'test'}
    filename = ydl.prepare_filename(info_dict)
    assert 'NA' in filename



def test_prepare_filename_resolution_with_no_dimensions():
    ydl = YoutubeDL()
    info_dict = {}
    filename = ydl.prepare_filename(info_dict)
    assert 'resolution' not in filename
    assert 'NA' in filename

def test_prepare_filename_with_custom_outtmpl():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 'test', 'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'test.mp4'



def test_prepare_filename_with_missing_fields():
    ydl = YoutubeDL()
    info_dict = {'id': 'test'}
    filename = ydl.prepare_filename(info_dict)
    assert 'NA' in filename




def test_prepare_filename_with_no_width_height():
    ydl = YoutubeDL()
    info_dict = {'id': 'test'}
    filename = ydl.prepare_filename(info_dict)
    assert 'resolution' not in filename
    assert 'NA' in filename



def test_prepare_filename_with_non_string_info_dict():
    ydl = YoutubeDL()
    info_dict = {'id': 123}
    filename = ydl.prepare_filename(info_dict)
    assert 'NA' in filename







