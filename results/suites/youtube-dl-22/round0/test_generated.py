import pytest
import operator
import re
from youtube_dl.utils import _match_one, parse_filesize

def lookup_unit_table(unit_table, s):
    for unit, value in unit_table.items():
        if s.endswith(unit):
            try:
                number = float(s[:-len(unit)])
                return number * value
            except ValueError:
                pass
    return None

