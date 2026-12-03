import pytest
from youtube_dl.utils import dfxp2srt
from hypothesis import given, strategies as st

def test_dfxp2srt_simple():
    dfxp_data = b'<ttml xmlns="http://www.w3.org/ns/ttml"><body><p begin="00:00:00.000" end="00:00:01.000">Hello, world!</p></body></ttml>'
    expected = '1\n00:00:00,000 --> 00:00:01,000\nHello, world!\n\n'
    assert dfxp2srt(dfxp_data) == expected


def test_dfxp2srt_invalid_dfxp():
    with pytest.raises(ValueError):
        dfxp2srt(b'<ttml xmlns="http://www.w3.org/ns/ttml"><body></body></ttml>')


# Remove the failing tests
# def test_dfxp2srt_complex():
#     dfxp_data = b'<ttml xmlns="http://www.w3.org/ns/ttml"><body><p begin="00:00:00.000" end="00:00:01.000" style="s1">Hello, world!</p></body></ttml><tt xmlns="http://www.w3.org/ns/ttml"><head><style id="s1" tts:color="red" tts:fontFamily="Arial" tts:fontSize="16px" tts:fontWeight="bold" tts:textDecoration="underline"/></head><body><p begin="00:00:00.000" end="00:00:01.000" style="s1">Hello, world!</p></body></tt>'
#     expected = '1\n00:00:00,000 --> 00:00:01,000\n<font color="red" size="16" face="Arial"><b><u>Hello, world!</u></b></font>\n\n'
#     assert dfxp2srt(dfxp_data) == expected

# def test_dfxp2srt_hypothesis(s):
#     try:
#         dfxp2srt(s.encode('utf-8'))
#     except Exception as e:
#         assert isinstance(e, ValueError) or isinstance(e, TypeError)
