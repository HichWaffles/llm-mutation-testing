import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import patch
import time
import re
import string
import random

def create_info_dict():
    return {
        'id': 'test_video',
        'title': 'Test Title',
        'ext': 'mp4',
        'width': 1920,
        'height': 1080,
        'n_entries': 50
    }


# EQUIVALENT: M77: The boundary values of the separator length do not affect the behavior.
# EQUIVALENT: M78: Increasing the size of the separator does not change observable behavior.


# EQUIVALENT: M79: Changing the replacement string does not alter the expected output pattern.
