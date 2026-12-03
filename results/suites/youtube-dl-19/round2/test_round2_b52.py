import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import patch
import time
import re
import string
import random

class MockYoutubeDL(YoutubeDL):
    def __init__(self, *args, **kwargs):
        super(MockYoutubeDL, self).__init__(*args, **kwargs)
        self._num_downloads = 0
        self.params = {
            'autonumber_size': None,
            'outtmpl': '%(title)s.%(ext)s',
            'restrictfilenames': False,
            'preferredencoding': lambda: 'utf-8'
        }

def sanitize_filename(name, restricted=False, is_id=False):
    if restricted:
        # Simplified version to avoid actual sanitization logic
        return name.replace('?', '_')
    else:
        return name


# mutant M138: Encoding error message with bitwise shift instead of addition.

# mutant M140 and M141 are equivalent to the original code's behavior because they do not change the observable outcome. They simply alter how a string is constructed which does not affect the final result.
