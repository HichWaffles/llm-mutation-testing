import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import patch
import time
import re
import string
import random
import os

def test_prepare_filename_mutant_M210():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 'Test', 'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert 'Test.mp4' in filename

def test_prepare_filename_mutant_M211():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 'Test', 'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert 'Test.mp4' in filename

def test_prepare_filename_mutant_M212():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 'Test', 'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert 'Test.mp4' in filename

def test_prepare_filename_mutant_M213():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 'Test', 'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert 'Test.mp4' in filename

# EQUIVALENT: M210: The change in the separator length does not affect the output
# EQUIVALENT: M211: The change in the separator length does not affect the output
# EQUIVALENT: M212: The change in the Python version check does not affect the output
# EQUIVALENT: M213: The change in the Python version check does not affect the output
