import pytest
from youtube_dl.utils import dfxp2srt
from hypothesis import given, strategies as st

# Test for mutant M51: Change 'i' to 'I'
def test_dfxp2srt_mutant_M51():
    dfxp_data = b"""<tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">
    <body>
        <p begin="00:00:00.000" end="00:00:01.000"><span style="fontStyle:italic">Italic</span></p>
    </body>
</tt>"""
    expected = "1\n00:00:00,000 --> 00:00:01,000\nItalic\n\n"
    assert dfxp2srt(dfxp_data) == expected

# Test for mutant M52: Change 'and v == 'underline'' to 'or v == 'underline''
def test_dfxp2srt_mutant_M52():
    dfxp_data = b"""<tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">
    <body>
        <p begin="00:00:00.000" end="00:00:01.000"><span style="textDecoration:underline">Underline</span></p>
    </body>
</tt>"""
    expected = "1\n00:00:00,000 --> 00:00:01,000\nUnderline\n\n"
    assert dfxp2srt(dfxp_data) == expected

# Test for mutant M53: Change 'and v == 'underline'' to 'or v == 'underline''
def test_dfxp2srt_mutant_M53():
    dfxp_data = b"""<tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">
    <body>
        <p begin="00:00:00.000" end="00:00:01.000"><span style="textDecoration:underline">Underline</span></p>
    </body>
</tt>"""
    expected = "1\n00:00:00,000 --> 00:00:01,000\nUnderline\n\n"
    assert dfxp2srt(dfxp_data) == expected

# Test for mutant M54: Change 'and v == 'underline'' to 'and v == 'XXunderlineXX''

# Test for mutant M55: Change 'and v == 'underline'' to 'and v == 'textdecoration''

# Test for mutant M56: Change 'and v == 'underline'' to 'and v == 'TEXTDECORATION''

# Test for mutant M57: Change 'and v == 'underline'' to 'and v != 'underline''

# Test for mutant M58: Change 'and v == 'underline'' to 'and v == 'XXunderlineXX''

# Test for mutant M59: Change 'and v == 'underline'' to 'and v == 'UNDERLINE''
