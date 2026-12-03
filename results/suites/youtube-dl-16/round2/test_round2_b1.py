import pytest
from youtube_dl.utils import dfxp2srt
from hypothesis import given, strategies as st
import xml.etree.ElementTree as ET

def create_dfxp_data(paragraphs):
    return f"""<?xml version="1.0" encoding="UTF-8"?>
    <tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">
        <body>
            {''.join(f'<p begin="{i}s" end="{i+1}s">{para}</p>' for i, para in enumerate(paragraphs))}
        </body>
    </tt>"""










