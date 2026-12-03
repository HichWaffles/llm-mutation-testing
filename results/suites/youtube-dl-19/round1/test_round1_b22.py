import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import patch
import time
import re
import string
import random
import os

# Test cases for prepare_filename method


def test_prepare_filename_default_outtmpl_with_missing_fields():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'title': 'Example', 'ext': 'mp4'}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'Example.mp4'




