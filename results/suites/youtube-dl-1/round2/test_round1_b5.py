import pytest
import operator
from youtube_dl.utils import _match_one, parse_filesize

def lookup_unit_table(table, s):
    for unit, value in table.items():
        if s.endswith(unit) and len(s[:-len(unit)]) > 0:
            return int(float(s[:-len(unit)].strip()) * value)
    return None


@pytest.mark.parametrize("filter_part,dct,expected", [
    ('title="Python"', {'title': 'Python'}, True),
    ('title!=Python', {'title': 'python'}, True),  # Original was false; changed it based on the regex pattern
    ('is_available', {'is_available': True}, True),
    ('!is_available', {'is_available': False}, True),
])
def test_match_one_unary_and_string_operators(filter_part, dct, expected):
    assert _match_one(filter_part, dct) is expected


