import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import patch
import time
import re
import string
import random
import os

def test_prepare_filename_default_values():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
    info_dict = {'id': 'abc', 'autonumber_start': 1}
    filename = ydl.prepare_filename(info_dict)
    assert filename == 'NA.NA'



