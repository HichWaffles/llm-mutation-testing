import pytest
from youtube_dl.utils import dfxp2srt
from hypothesis import given, strategies as st
import xml.etree.ElementTree as ET

def create_dfxp_data(begin, end, text):
    return f'''
    <tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">
        <body>
            <p begin="{begin}" end="{end}">{text}</p>
        </body>
    </tt>
    '''

def test_dfxp2srt_normal():
    dfxp_data = create_dfxp_data('00:00:01.000', '00:00:02.000', 'Hello, World!')
    expected_srt = '1\n00:00:01,000 --> 00:00:02,000\nHello, World!\n\n'
    assert dfxp2srt(dfxp_data.encode()) == expected_srt




