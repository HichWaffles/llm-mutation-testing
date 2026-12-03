import pytest
from youtube_dl.utils import dfxp2srt
from hypothesis import given, strategies as st
import xml.etree.ElementTree as ET

def create_dfxp_data(paras):
    return b''.join([
        b'<tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">',
        b'<head><styling><style id="s1" tts:color="red"/></styling></head>',
        b'<body>',
        b''.join([f'<p begin="{i}s" dur="1s" style="s1">Para {i}</p>' for i in range(1, paras + 1)]),
        b'</body></tt>'
    ])


def test_dfxp2srt_no_paras():
    dfxp_data = b'<tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling"><body></body></tt>'
    with pytest.raises(ValueError) as exc_info:
        dfxp2srt(dfxp_data)
    assert str(exc_info.value) == 'Invalid dfxp/TTML subtitle'








