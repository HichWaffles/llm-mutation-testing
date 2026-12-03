import pytest
from youtube_dl.utils import dfxp2srt
from hypothesis import given, strategies as st
import xml.etree.ElementTree as ET
import functools

def xpath_with_ns(tag, ns_map):
    return f"{{{ns_map[tag.split(':')[0]]}}}{tag.split(':')[1]}"

def compat_etree_fromstring(data):
    return ET.fromstring(data)

def parse_dfxp_time_expr(time_expr):
    if time_expr is None:
        return None
    parts = time_expr.split(':')
    return int(parts[0]) * 3600 + int(parts[1]) * 60 + float(parts[2])

def srt_subtitles_timecode(time_expr):
    hours = time_expr // 3600
    minutes = (time_expr % 3600) // 60
    seconds = time_expr % 60
    return f"{hours:02}:{minutes:02}:{seconds:06.3f}"

def xpath_element(element, paths):
    for path in paths:
        result = element.find(path)
        if result is not None:
            return result
    return None











