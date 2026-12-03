import pytest
from youtube_dl.utils import dfxp2srt
from hypothesis import given, strategies as st

def test_dfxp2srt_with_case_insensitive_namespace():
    dfxp_data = b'<ttml xmlns="http://www.w3.org/ns/ttml" xmlns:tts="HTTP://WWW.W3.ORG/NS/TTML#STYLING"><tt><body><p begin="00:00:00.000" end="00:00:01.000"><span style="color:red;">Hello</span></p></body></tt></ttml>'
    expected_srt = '1\n00:00:00,000 --> 00:00:01,000\nHello\n\n'
    assert dfxp2srt(dfxp_data) == expected_srt

def test_dfxp2srt_with_empty_styles():
    dfxp_data = b'<ttml xmlns="http://www.w3.org/ns/ttml"><tt><body><p begin="00:00:00.000" end="00:00:01.000"><span style="">Hello</span></p></body></tt></ttml>'
    expected_srt = '1\n00:00:00,000 --> 00:00:01,000\nHello\n\n'
    assert dfxp2srt(dfxp_data) == expected_srt

def test_dfxp2srt_with_missing_style():
    dfxp_data = b'<ttml xmlns="http://www.w3.org/ns/ttml"><tt><body><p begin="00:00:00.000" end="00:00:01.000"><span style="color:red;">Hello</span></p></body></tt></ttml>'
    expected_srt = '1\n00:00:00,000 --> 00:00:01,000\nHello\n\n'
    assert dfxp2srt(dfxp_data) == expected_srt

def test_dfxp2srt_with_invalid_style():
    dfxp_data = b'<ttml xmlns="http://www.w3.org/ns/ttml"><tt><body><p begin="00:00:00.000" end="00:00:01.000"><span style="color:red;invalid:style;">Hello</span></p></body></tt></ttml>'
    expected_srt = '1\n00:00:00,000 --> 00:00:01,000\nHello\n\n'
    assert dfxp2srt(dfxp_data) == expected_srt

