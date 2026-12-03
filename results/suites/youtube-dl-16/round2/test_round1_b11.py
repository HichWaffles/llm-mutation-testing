import pytest
from youtube_dl.utils import dfxp2srt
from hypothesis import given, strategies as st
import xml.etree.ElementTree as ET

def create_dfxp_data(paragraphs):
    return f"""<?xml version="1.0" encoding="UTF-8"?>
    <tt xmlns="http://www.w3.org/ns/ttml" xmlns:tts="http://www.w3.org/ns/ttml#styling">
        <body>
            {''.join(f'<p begin="00:00:0{i}.000" end="00:00:0{i+1}.000">{paragraph}</p>' for i, paragraph in enumerate(paragraphs))}
        </body>
    </tt>"""




def test_dfxp2srt_invalid_dfxp():
    with pytest.raises(ValueError):
        dfxp2srt(b"<tt></tt>")











