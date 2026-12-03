import pytest
import re
import functools
import xml.etree.ElementTree as ET
from youtube_dl.utils import parse_dfxp_time_expr, dfxp2srt, xpath_with_ns, str_or_none, srt_subtitles_timecode

def compat_etree_fromstring(s):
    return ET.fromstring(s)

def compat_str(v):
    return v if isinstance(v, str) else v.decode('utf-8')


