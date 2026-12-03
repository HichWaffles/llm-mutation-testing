import pytest
from youtube_dl.utils import dfxp2srt

# Test cases for the first part of dfxp2srt (lines 2574-2605)

@pytest.mark.parametrize("dfxp_data, expected", [
    (b'<tt xmlns="http://www.w3.org/ns/ttml"><p begin="0s" end="1s">Hello</p></tt>', '1\n00:00:00,000 --> 00:00:01,000\nHello\n\n'),
    (b'<tt xmlns="http://www.w3.org/ns/ttml"><p begin="0s" dur="1s">Hello</p></tt>', '1\n00:00:00,000 --> 00:00:01,000\nHello\n\n'),
])
def test_dfxp2srt(dfxp_data, expected):
    assert dfxp2srt(dfxp_data) == expected

# Hypothesis property test for dfxp2srt
from hypothesis import given, strategies as st

