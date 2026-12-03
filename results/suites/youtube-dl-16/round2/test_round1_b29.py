import pytest
from youtube_dl.utils import dfxp2srt
from hypothesis import given, strategies as st

def test_dfxp2srt_with_style_id():
    dfxp_data = b"""<?xml version="1.0" encoding="UTF-8"?>
    <tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">
        <head>
            <styling>
                <style id="s1" tts:color="red"/>
            </styling>
        </head>
        <body>
            <p begin="00:00:01.000" dur="00:00:02.000" style="s1">Hello</p>
        </body>
    </tt>"""
    expected = "1\n00:00:01,000 --> 00:00:03,000\n<font color=\"red\">Hello</font>\n\n"
    assert dfxp2srt(dfxp_data) == expected




def test_dfxp2srt_with_no_paragraphs():
    dfxp_data = b"""<?xml version="1.0" encoding="UTF-8"?>
    <tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">
        <body/>
    </tt>"""
    with pytest.raises(ValueError):
        dfxp2srt(dfxp_data)
