import re
import operator
import pytest
from youtube_dl.YoutubeDL import YoutubeDL



def test_string_operator_negation():
    ydl = YoutubeDL()
    filt = ydl._build_format_filter('format_id != mp4') 
    assert filt({'format_id': 'mp3'}) == True
    assert filt({'format_id': 'mp4'}) == False






# EQUIVALENT: M12: invalid operator used for regex pattern, no observable behavior change.
