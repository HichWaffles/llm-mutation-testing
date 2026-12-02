import pytest
import operator
import re
import youtube_dl
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import Mock, patch









def test_string_operator_ext_not_equal():
    ydl = YoutubeDL()
