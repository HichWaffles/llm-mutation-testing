import pytest
from youtube_dl.utils import dfxp2srt
from hypothesis import given, strategies as st
import xml.etree.ElementTree as ET
import itertools
from datetime import timedelta

# Test normal DFXP to SRT conversion
def test_dfxp2srt_normal():
    dfxp_data = b"""<?xml version="1.0" encoding="UTF-8"?>
    <tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">
        <body>
            <p begin="00:00:01.000" dur="00:00:02.000">Hello, world!</p>
        </body>
    </tt>"""
    expected_srt = "1\n00:00:01,000 --> 00:00:03,000\nHello, world!\n\n"
    assert dfxp2srt(dfxp_data) == expected_srt

# Test DFXP with unsupported styling
def test_dfxp2srt_unsupported_styling():
    dfxp_data = b"""<?xml version="1.0" encoding="UTF-8"?>
    <tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">
        <body>
            <p begin="00:00:01.000" dur="00:00:02.000" style="unsupported">Hello, world!</p>
        </body>
    </tt>"""
    expected_srt = "1\n00:00:01,000 --> 00:00:03,000\nHello, world!\n\n"
    assert dfxp2srt(dfxp_data) == expected_srt

# Test DFXP with nested styles
def test_dfxp2srt_nested_styles():
    dfxp_data = b"""<?xml version="1.0" encoding="UTF-8"?>
    <tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">
        <body>
            <style id="parent" tts:color="red"/>
            <style id="child" style="parent" tts:fontFamily="Arial"/>
            <p begin="00:00:01.000" dur="00:00:02.000" style="child">Hello, world!</p>
        </body>
    </tt>"""
    expected_srt = "1\n00:00:01,000 --> 00:00:03,000\n<font color=\"red\" face=\"Arial\">Hello, world!</font>\n\n"
    assert dfxp2srt(dfxp_data) == expected_srt

# Test DFXP with missing end time and duration

# Test DFXP with invalid namespace
def test_dfxp2srt_invalid_namespace():
    dfxp_data = b"""<?xml version="1.0" encoding="UTF-8"?>
    <tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">
        <body>
            <p begin="00:00:01.000" dur="00:00:02.000">Hello, world!</p>
        </body>
    </tt>"""
    dfxp_data = dfxp_data.replace(b'http://www.w3.org/ns/ttml', b'http://invalid.namespace')
    with pytest.raises(ValueError):
        dfxp2srt(dfxp_data)

# Test DFXP with empty body
def test_dfxp2srt_empty_body():
    dfxp_data = b"""<?xml version="1.0" encoding="UTF-8"?>
    <tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">
        <body/>
    </tt>"""
    with pytest.raises(ValueError):
        dfxp2srt(dfxp_data)

# Test DFXP with multiple paragraphs
def test_dfxp2srt_multiple_paragraphs():
    dfxp_data = b"""<?xml version="1.0" encoding="UTF-8"?>
    <tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">
        <body>
            <p begin="00:00:01.000" dur="00:00:02.000">Hello, world!</p>
            <p begin="00:00:03.000" dur="00:00:02.000">Goodbye, world!</p>
        </body>
    </tt>"""
    expected_srt = """1\n00:00:01,000 --> 00:00:03,000\nHello, world!\n\n2\n00:00:03,000 --> 00:00:05,000\nGoodbye, world!\n\n"""
    assert dfxp2srt(dfxp_data) == expected_srt

# Test DFXP with unsupported tags

# Test DFXP with unsupported attributes
def test_dfxp2srt_unsupported_attributes():
    dfxp_data = b"""<?xml version="1.0" encoding="UTF-8"?>
    <tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">
        <body>
            <p begin="00:00:01.000" dur="00:00:02.000" unsupported="value">Hello, world!</p>
        </body>
    </tt>"""
    expected_srt = """1\n00:00:01,000 --> 00:00:03,000\nHello, world!\n\n"""
    assert dfxp2srt(dfxp_data) == expected_srt

# Test DFXP with unsupported namespace in style
def test_dfxp2srt_unsupported_namespace_in_style():
    dfxp_data = b"""<?xml version="1.0" encoding="UTF-8"?>
    <tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">
        <body>
            <style id="unsupported" xmlns:tt="http://www.w3.org/ns/ttml" tt:color="red"/>
            <p begin="00:00:01.000" dur="00:00:02.000" style="unsupported">Hello, world!</p>
        </body>
    </tt>"""
    expected_srt = """1\n00:00:01,000 --> 00:00:03,000\nHello, world!\n\n"""
    assert dfxp2srt(dfxp_data) == expected_srt

# Test DFXP with unsupported namespace in body
def test_dfxp2srt_unsupported_namespace_in_body():
    dfxp_data = b"""<?xml version="1.0" encoding="UTF-8"?>
    <tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">
        <body xmlns:tt="http://www.w3.org/ns/ttml">
            <p begin="00:00:01.000" dur="00:00:02.000">Hello, world!</p>
        </body>
    </tt>"""
    expected_srt = """1\n00:00:01,000 --> 00:00:03,000\nHello, world!\n\n"""
    assert dfxp2srt(dfxp_data) == expected_srt

# Test DFXP with unsupported namespace in style attribute
def test_dfxp2srt_unsupported_namespace_in_style_attribute():
    dfxp_data = b"""<?xml version="1.0" encoding="UTF-8"?>
    <tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">
        <body>
            <p begin="00:00:01.000" dur="00:00:02.000" style="http://www.w3.org/ns/ttml#style:color=red">Hello, world!</p>
        </body>
    </tt>"""
    expected_srt = """1\n00:00:01,000 --> 00:00:03,000\nHello, world!\n\n"""
    assert dfxp2srt(dfxp_data) == expected_srt

# Test DFXP with unsupported namespace in style value

# Test DFXP with unsupported namespace in style attribute value
def test_dfxp2srt_unsupported_namespace_in_style_attribute_value():
    dfxp_data = b"""<?xml version="1.0" encoding="UTF-8"?>
    <tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">
        <body>
            <p begin="00:00:01.000" dur="00:00:02.000" style="http://www.w3.org/ns/ttml#style:color=red">Hello, world!</p>
        </body>
    </tt>"""
