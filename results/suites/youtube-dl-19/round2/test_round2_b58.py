import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import patch
import time
import re
import string
import random
import os

def test_prepare_filename_normal():
    ydl = YoutubeDL({'restrictfilenames': False})
    info_dict = {'id': 'abc', 'title': 'Example Title'}
    filename = ydl.prepare_filename(info_dict)
    assert isinstance(filename, str)



