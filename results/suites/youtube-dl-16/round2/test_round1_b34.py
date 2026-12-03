import pytest
from youtube_dl.utils import dfxp2srt
from hypothesis import given, strategies as st
import xml.etree.ElementTree as ET
import itertools

def create_dfxp_data(paras):
    return b'<tt xmlns="http://www.w3.org/ns/ttml"><body><p begin="00:00:01.000" end="00:00:02.000">{}</p></body></tt>'.format(paras.encode('utf-8'))








