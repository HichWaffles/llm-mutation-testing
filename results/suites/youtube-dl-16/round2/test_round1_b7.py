import pytest
from youtube_dl.utils import dfxp2srt
from hypothesis import given, strategies as st

def test_dfxp2srt_with_empty_style():
    dfxp_data = b'<tt xmlns="http://www.w3.org/ns/ttml"><p begin="00:00:00.000" end="00:00:01.000"><span style=""/>Hello</p></tt>'
    expected = '1\n00:00:00,000 --> 00:00:01,000\nHello\n\n'
    assert dfxp2srt(dfxp_data) == expected





