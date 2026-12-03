import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import patch
import time
import re
import string
import random
import os










def test_prepare_filename_resolution_with_uppercase_resolution_none_uppercase_slash():
    ydl = YoutubeDL({'outtmpl': '%(title)s.%(ext)s'})
