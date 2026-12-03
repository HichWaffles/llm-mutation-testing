import pytest
from datetime import datetime, timedelta
import calendar
import re
from youtube_dl.utils import parse_iso8601
from hypothesis import given, strategies as st





@pytest.mark.hypothesis
@given(date_str=st.text(alphabet=st.characters(whitelist_categories=('Lu', 'Ll', 'Nd', 'Pc', 'Pd', 'Zs')), min_size=1, max_size=50))
def test_parse_iso8601_hypothesis(date_str):
    try:
        timestamp = parse_iso8601(date_str)
        if timestamp is not None:
            dt = datetime.fromtimestamp(timestamp)
            assert parse_iso8601(dt.strftime('%Y-%m-%dT%H:%M:%S')) == timestamp
    except ValueError:
        pass
