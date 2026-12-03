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
    ydl = YoutubeDL()
    info_dict = {
        'id': 'test_id',
        'title': 'Test Title',
        'ext': 'mp4',
        'width': 1920,
        'height': 1080,
        'n_entries': 10
    }
    expected_filename = 'Test Title-test_id.mp4'
    assert ydl.prepare_filename(info_dict) == expected_filename











