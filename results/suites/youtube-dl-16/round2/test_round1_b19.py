import pytest
from youtube_dl.utils import dfxp2srt
from hypothesis import given, strategies as st

def test_dfxp2srt_normal():
    dfxp_data = b"""<?xml version="1.0" encoding="UTF-8"?>
    <tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">
        <body>
            <p begin="00:00:00.000" end="00:00:01.000">Hello, world!</p>
        </body>
    </tt>"""
    expected = "1\n00:00:00,000 --> 00:00:01,000\nHello, world!\n\n"
    assert dfxp2srt(dfxp_data) == expected

def test_dfxp2srt_empty():
    dfxp_data = b"""<?xml version="1.0" encoding="UTF-8"?>
    <tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">
        <body/>
    </tt>"""
    with pytest.raises(ValueError):
        dfxp2srt(dfxp_data)



def test_dfxp2srt_missing_dur():
    dfxp_data = b"""<?xml version="1.0" encoding="UTF-8"?>
    <tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">
        <body>
            <p begin="00:00:00.000" end="00:00:01.000">Hello, world!</p>
        </body>
    </tt>"""
    expected = "1\n00:00:00,000 --> 00:00:01,000\nHello, world!\n\n"
    assert dfxp2srt(dfxp_data) == expected








