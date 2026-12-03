import pytest
from youtube_dl.utils import dfxp2srt
from hypothesis import given, strategies as st


def test_dfxp2srt_no_style():
    dfxp_data = b"""<?xml version="1.0" encoding="UTF-8"?>
    <tt xmlns="http://www.w3.org/ns/ttml">
        <body>
            <p begin="00:00:01.000" end="00:00:05.000">Hello, world!</p>
        </body>
    </tt>"""
    expected = "1\n00:00:01,000 --> 00:00:05,000\nHello, world!\n\n"
    assert dfxp2srt(dfxp_data) == expected










def test_dfxp2srt_mutant_M343():
    dfxp_data = b"""<?xml version="1.0" encoding="UTF-8"?>
    <tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">
        <head>
            <styling>
                <style id="s1" tts:color="red" tts:fontFamily="Arial" tts:fontSize="16px" tts:fontWeight="bold" tts:textDecoration="underline"/>
            </styling>
        </head>
        <body>
            <p begin="00:00:01.000" end="00:00:05.000" style="s1">Hello, world!</p>
        </body>
    </tt>"""
    expected = "1\n00:00:01,000 --> 00:00:05,000\n<font color=\"red\" size=\"16\" face=\"Arial\" bold=\"\" underline=\"\">Hello, world!</font>\n\n"
