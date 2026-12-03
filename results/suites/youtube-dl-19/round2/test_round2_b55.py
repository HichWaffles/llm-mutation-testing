import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import patch
import time
import re
import string
import random

def generate_info_dict(override=None):
    info_dict = {
        'id': 'test_id',
        'title': 'Test Title',
        'ext': 'mp4',
        'width': 1920,
        'height': 1080,
        'n_entries': 50,
        '_num_downloads': 3
    }
    if override:
        info_dict.update(override)
    return info_dict









# EQUIVALENT: M150 & M151: The 'report_error' method should use '+' not '&' to concatenate strings.
# EQUIVALENT: M152: Similar as above but with different line structure.



