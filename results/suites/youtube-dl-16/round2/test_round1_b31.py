import pytest
from youtube_dl.utils import dfxp2srt
from hypothesis import given, strategies as st

def test_dfxp2srt_default_style_none():
    dfxp_data = b'<tt xmlns="http://www.w3.org/ns/ttml"><body><p begin="00:00:00.000" end="00:00:01.000">Hello</p></body></tt>'
    expected = '1\n00:00:00,000 --> 00:00:01,000\nHello\n\n'
    assert dfxp2srt(dfxp_data) == expected

def test_dfxp2srt_element_style_none():
    dfxp_data = b'<tt xmlns="http://www.w3.org/ns/ttml"><body><p style="s1" begin="00:00:00.000" end="00:00:01.000">Hello</p></body></tt>'
    expected = '1\n00:00:00,000 --> 00:00:01,000\nHello\n\n'
    assert dfxp2srt(dfxp_data) == expected


