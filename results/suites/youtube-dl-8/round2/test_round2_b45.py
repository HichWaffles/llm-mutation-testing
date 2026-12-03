import pytest
from youtube_dl.YoutubeDL import YoutubeDL
import itertools




def test_merge_selector_missing_closing_bracket():
    ydl = YoutubeDL()
