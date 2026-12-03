import pytest
from youtube_dl.utils import dfxp2srt
from hypothesis import given, strategies as st
import xml.etree.ElementTree as ET

def create_dfxp_data(paras):
    return b"""<?xml version="1.0" encoding="UTF-8"?>
    <tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">
        <head>
            <styling>
                <style id="default" tts:color="white" tts:fontFamily="Arial" tts:fontSize="10px" tts:fontWeight="bold" tts:textDecoration="underline"/>
            </styling>
        </head>
        <body>
            <p begin="00:00:00.000" dur="00:00:01.000" style="default">{}</p>
        </body>
    </tt>""".format(paras)











