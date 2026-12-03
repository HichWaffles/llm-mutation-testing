import re
from youtube_dl.utils import parse_duration, float_or_none


def test_parse_duration_seconds():
    assert parse_duration('10s') == 10
    assert parse_duration('10 sec') == 10
    assert parse_duration('10 secs') == 10






def test_parse_duration_hours_minutes_seconds():
    assert parse_duration('1h2m3s') == 3723
    assert parse_duration('1 hour 2 minutes 3 seconds') == 3723


def test_parse_duration_minutes_seconds():
    assert parse_duration('1m2s') == 62
    assert parse_duration('1 minute 2 seconds') == 62








def test_parse_duration_invalid():
    assert parse_duration(None) is None
    assert parse_duration(' ') is None
    assert parse_duration('\t\n\r') is None
