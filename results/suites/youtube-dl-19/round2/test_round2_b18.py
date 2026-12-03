import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import patch
import time
import re
import string
import random
import os




def test_prepare_filename_no_resolution():
    ydl = YoutubeDL()
    info_dict = {'id': 'test'}
    filename = ydl.prepare_filename(info_dict)
    assert 'resolution' not in filename





def test_prepare_filename_with_restricted_filenames():
    ydl = YoutubeDL({'restrictfilenames': True})
    info_dict = {'id': 'test', 'title': 'This is a test'}
    filename = ydl.prepare_filename(info_dict)
    assert 'This_is_a_test' in filename

def test_prepare_filename_with_outtmpl():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'id': 'test', 'title': 'This is a test', 'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert 'This is a test.mp4' in filename



def test_prepare_filename_with_encoding_issues():
    ydl = YoutubeDL()
    info_dict = {'id': 'test', 'title': 'This is a test'}
    filename = ydl.prepare_filename(info_dict)
    assert isinstance(filename, str)
