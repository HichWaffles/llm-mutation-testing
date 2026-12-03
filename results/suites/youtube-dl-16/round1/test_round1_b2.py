import pytest
from youtube_dl.utils import dfxp2srt
from hypothesis import given, strategies as st
import xml.etree.ElementTree as ET

def create_dfxp_data(paras):
    return b''.join([
        b'<tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">',
        b'<head><styling><style id="default" tts:color="white" tts:fontFamily="Arial" tts:fontSize="16px"/></styling></head>',
        b'<body>',
        b''.join([f'<p begin="{i}s" end="{i+1}s" style="default">{para}</p>'.encode('utf-8') for i, para in enumerate(paras)]),
        b'</body></tt>'
    ])




