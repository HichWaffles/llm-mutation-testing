import pytest
from youtube_dl.utils import dfxp2srt
from hypothesis import given, strategies as st







def test_dfxp2srt_missing_body():
    dfxp_data = b"""
    <tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">
        <head>
            <styling>
                <style id="bold" tts:fontWeight="bold"/>
            </styling>
        </head>
    </tt>
    """
    with pytest.raises(ValueError):
        dfxp2srt(dfxp_data)

def test_dfxp2srt_missing_p():
    dfxp_data = b"""
    <tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">
        <head>
            <styling>
                <style id="bold" tts:fontWeight="bold"/>
            </styling>
        </head>
        <body/>
    </tt>
    """
    with pytest.raises(ValueError):
        dfxp2srt(dfxp_data)

