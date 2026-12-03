import pytest
from youtube_dl.utils import dfxp2srt
from hypothesis import given, strategies as st

def test_dfxp2srt_simple():
    dfxp_data = b'<tt xmlns="http://www.w3.org/ns/ttml"><p begin="00:00:00.000" end="00:00:01.000">Hello</p></tt>'
    expected = '1\n00:00:00,000 --> 00:00:01,000\nHello\n\n'
    assert dfxp2srt(dfxp_data) == expected

def test_dfxp2srt_multiple_paragraphs():
    dfxp_data = b'<tt xmlns="http://www.w3.org/ns/ttml"><p begin="00:00:00.000" end="00:00:01.000">Hello</p><p begin="00:00:01.000" end="00:00:02.000">World</p></tt>'
    expected = '1\n00:00:00,000 --> 00:00:01,000\nHello\n\n2\n00:00:01,000 --> 00:00:02,000\nWorld\n\n'
    assert dfxp2srt(dfxp_data) == expected

