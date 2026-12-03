import pytest
from youtube_dl.utils import dfxp2srt
from hypothesis import given, strategies as st

def test_dfxp2srt_mutant_M21():
    dfxp_data = b'<ttml:tt xmlns:ttml="http://www.w3.org/ns/ttml"><ttml:p begin="00:00:00.000" end="00:00:01.000">Hello</ttml:p></ttml:tt>'
    expected = '1\n00:00:00,000 --> 00:00:01,000\nHello\n\n'
    assert dfxp2srt(dfxp_data) == expected

def test_dfxp2srt_mutant_M22():
    dfxp_data = b'<ttml:tt xmlns:ttml="http://www.w3.org/ns/ttml"><ttml:p begin="00:00:00.000" end="00:00:01.000">Hello</ttml:p></ttml:tt>'
    expected = '1\n00:00:00,000 --> 00:00:01,000\nHello\n\n'
    assert dfxp2srt(dfxp_data) == expected

