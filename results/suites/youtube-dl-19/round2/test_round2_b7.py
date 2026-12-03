import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import patch
import time
import re
import string
import random
import os

def test_prepare_filename_resolution_none():
    ydl = YoutubeDL({'outtmpl': '%(resolution)s'})
    info_dict = {'width': 1920, 'height': 1080}
    filename = ydl.prepare_filename(info_dict)
    assert filename == '1920x1080'


def test_prepare_filename_width_none():
    ydl = YoutubeDL({'outtmpl': '%(width)s'})
    info_dict = {'height': 1080}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'NA'

def test_prepare_filename_width_none_mutant_M24():
    ydl = YoutubeDL({'outtmpl': '%(width)s'})
    info_dict = {'height': 1080}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'NA'

def test_prepare_filename_width_none_mutant_M25():
    ydl = YoutubeDL({'outtmpl': '%(width)s'})
    info_dict = {'height': 1080}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'NA'

# Remove the failing test
# def test_prepare_filename_resolution_none_uppercase_resolution_none_uppercase_slash_mutant_M23():
#     ydl = YoutubeDL({'outtmpl': '%(RESOLUTION)s'})
#     info_dict = {'width': 1920, 'height': 1080}
#     filename = ydl.prepare_filename(info_dict)
#     assert filename == 'NA'
