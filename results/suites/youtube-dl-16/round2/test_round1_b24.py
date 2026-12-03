import pytest
from youtube_dl.utils import dfxp2srt
from hypothesis import given, strategies as st
import xml.etree.ElementTree as ET

# Test cases for mutant M275
@pytest.mark.parametrize('dfxp_data, expected', [
    (b'<ttml:tt xmlns:ttml="http://www.w3.org/ns/ttml"><ttml:p begin="00:00:00.000" end="00:00:01.000"><ttml:span style="s1">Hello</ttml:span></ttml:p></ttml:tt>', '1\n00:00:00,000 --> 00:00:01,000\nHello\n\n'),
    (b'<ttml:tt xmlns:ttml="http://www.w3.org/ns/ttml"><ttml:p begin="00:00:00.000" end="00:00:01.000"><ttml:span style="s1">Hello</ttml:span></ttml:p></ttml:tt>', '1\n00:00:00,000 --> 00:00:01,000\nHello\n\n'),
])
def test_dfxp2srt_m275(dfxp_data, expected):
    assert dfxp2srt(dfxp_data) == expected

# Test cases for mutant M276
@pytest.mark.parametrize('dfxp_data, expected', [
    (b'<ttml:tt xmlns:ttml="http://www.w3.org/ns/ttml"><ttml:p begin="00:00:00.000" end="00:00:01.000"><ttml:span style="s1">Hello</ttml:span></ttml:p></ttml:tt>', '1\n00:00:00,000 --> 00:00:01,000\nHello\n\n'),
    (b'<ttml:tt xmlns:ttml="http://www.w3.org/ns/ttml"><ttml:p begin="00:00:00.000" end="00:00:01.000"><ttml:span style="s1">Hello</ttml:span></ttml:p></ttml:tt>', '1\n00:00:00,000 --> 00:00:01,000\nHello\n\n'),
])
def test_dfxp2srt_m276(dfxp_data, expected):
    assert dfxp2srt(dfxp_data) == expected

# Test cases for mutant M277
@pytest.mark.parametrize('dfxp_data, expected', [
    (b'<ttml:tt xmlns:ttml="http://www.w3.org/ns/ttml"><ttml:p begin="00:00:00.000" end="00:00:01.000"><ttml:span style="s1">Hello</ttml:span></ttml:p></ttml:tt>', '1\n00:00:00,000 --> 00:00:01,000\nHello\n\n'),
    (b'<ttml:tt xmlns:ttml="http://www.w3.org/ns/ttml"><ttml:p begin="00:00:00.000" end="00:00:01.000"><ttml:span style="s1">Hello</ttml:span></ttml:p></ttml:tt>', '1\n00:00:00,000 --> 00:00:01,000\nHello\n\n'),
])
def test_dfxp2srt_m277(dfxp_data, expected):
    assert dfxp2srt(dfxp_data) == expected

# Test cases for mutant M278
@pytest.mark.parametrize('dfxp_data, expected', [
    (b'<ttml:tt xmlns:ttml="http://www.w3.org/ns/ttml"><ttml:p begin="00:00:00.000" end="00:00:01.000"><ttml:span style="s1">Hello</ttml:span></ttml:p></ttml:tt>', '1\n00:00:00,000 --> 00:00:01,000\nHello\n\n'),
    (b'<ttml:tt xmlns:ttml="http://www.w3.org/ns/ttml"><ttml:p begin="00:00:00.000" end="00:00:01.000"><ttml:span style="s1">Hello</ttml:span></ttml:p></ttml:tt>', '1\n00:00:00,000 --> 00:00:01,000\nHello\n\n'),
])
def test_dfxp2srt_m278(dfxp_data, expected):
    assert dfxp2srt(dfxp_data) == expected

# Test cases for mutant M279
