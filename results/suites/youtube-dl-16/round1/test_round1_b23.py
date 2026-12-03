import pytest
from youtube_dl.utils import dfxp2srt
from hypothesis import given, strategies as st
import xml.etree.ElementTree as ET

def test_dfxp2srt_with_style_inheritance():
    dfxp_data = b"""<?xml version="1.0" encoding="UTF-8"?>
    <tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">
        <head>
            <styling>
                <style id="base" tts:color="red" tts:fontSize="16px"/>
                <style id="child" style="base" tts:fontWeight="bold"/>
            </styling>
        </head>
        <body>
            <p begin="00:00:00.000" dur="00:00:01.000" style="child">Hello</p>
        </body>
    </tt>"""
    expected = "1\n00:00:00,000 --> 00:00:01,000\n<b><font color=\"red\" size=\"16px\">Hello</font></b>\n\n"
    assert dfxp2srt(dfxp_data) == expected

def test_dfxp2srt_with_invalid_style():
    dfxp_data = b"""<?xml version="1.0" encoding="UTF-8"?>
    <tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">
        <head>
            <styling>
                <style id="invalid" tts:invalid="value"/>
            </styling>
        </head>
        <body>
            <p begin="00:00:00.000" dur="00:00:01.000" style="invalid">Hello</p>
        </body>
    </tt>"""
    expected = "1\n00:00:00,000 --> 00:00:01,000\nHello\n\n"
    assert dfxp2srt(dfxp_data) == expected

def test_dfxp2srt_with_no_style():
    dfxp_data = b"""<?xml version="1.0" encoding="UTF-8"?>
    <tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">
        <head/>
        <body>
            <p begin="00:00:00.000" dur="00:00:01.000">Hello</p>
        </body>
    </tt>"""
    expected = "1\n00:00:00,000 --> 00:00:01,000\nHello\n\n"
    assert dfxp2srt(dfxp_data) == expected

def test_dfxp2srt_with_no_body():
    dfxp_data = b"""<?xml version="1.0" encoding="UTF-8"?>
    <tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">
        <head/>
        <body/>
    </tt>"""
    with pytest.raises(ValueError):
        dfxp2srt(dfxp_data)

@given(st.text())
def test_dfxp2srt_with_invalid_xml(xml_data):
    with pytest.raises(ET.ParseError):
        dfxp2srt(xml_data.encode('utf-8'))
