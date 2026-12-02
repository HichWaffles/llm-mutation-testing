import pytest
import operator
import re
import youtube_dl
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import Mock, patch






def test_numeric_filter_width_not_equal():
    ydl = YoutubeDL()
