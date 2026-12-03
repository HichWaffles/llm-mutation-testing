import re
from youtube_dl.utils import parse_duration, float_or_none

def test_parse_duration_none():
    assert parse_duration(None) is None

def test_parse_duration_empty_string():
    assert parse_duration('') is None

def test_parse_duration_only_minutes():
    assert parse_duration('10 mins') == 10 * 60
    assert parse_duration('10.5 mins') == 10.5 * 60
    assert parse_duration('10.5 min') == 10.5 * 60
    assert parse_duration('10.5minutes') == 10.5 * 60

def test_parse_duration_only_hours():
    assert parse_duration('1 hour') == 1 * 60 * 60
    assert parse_duration('1.5 hours') == 1.5 * 60 * 60
    assert parse_duration('1.5 hour') == 1.5 * 60 * 60
    assert parse_duration('1.5hours') == 1.5 * 60 * 60

def test_parse_duration_hours_minutes_seconds():
    assert parse_duration('1 hour 20 mins 30 secs') == 1 * 60 * 60 + 20 * 60 + 30
    assert parse_duration('1 hour 20 mins 30.5 secs') == 1 * 60 * 60 + 20 * 60 + 30.5
    assert parse_duration('1 hour 20 mins 30.5 sec') == 1 * 60 * 60 + 20 * 60 + 30.5
    assert parse_duration('1 hour 20 mins 30.5seconds') == 1 * 60 * 60 + 20 * 60 + 30.5


def test_parse_duration_minutes_seconds():
    assert parse_duration('20 mins 30 secs') == 20 * 60 + 30
    assert parse_duration('20 mins 30.5 secs') == 20 * 60 + 30.5
    assert parse_duration('20 mins 30.5 sec') == 20 * 60 + 30.5
    assert parse_duration('20 mins 30.5seconds') == 20 * 60 + 30.5

def test_parse_duration_minutes():
    assert parse_duration('20 mins') == 20 * 60
    assert parse_duration('20 min') == 20 * 60
    assert parse_duration('20mins') == 20 * 60

def test_parse_duration_seconds():
    assert parse_duration('30 secs') == 30
    assert parse_duration('30.5 secs') == 30.5
    assert parse_duration('30.5 sec') == 30.5
    assert parse_duration('30.5seconds') == 30.5


def test_parse_duration_invalid():
    assert parse_duration('10 minuets') is None
    assert parse_duration('10 minuets 20 secs') is None
    assert parse_duration('10 minuets 20 sec') is None
    assert parse_duration('10 minuets 20seconds') is None
    assert parse_duration('10 minuets 20.5 secs') is None
    assert parse_duration('10 minuets 20.5 sec') is None
    assert parse_duration('10 minuets 20.5seconds') is None
    assert parse_duration('10 minuets 20 mins') is None
    assert parse_duration('10 minuets 20 min') is None
    assert parse_duration('10 minuets 20mins') is None
    assert parse_duration('10 minuets 20 mins 30 secs') is None
    assert parse_duration('10 minuets 20 mins 30.5 secs') is None
    assert parse_duration('10 minuets 20 mins 30.5 sec') is None
    assert parse_duration('10 minuets 20 mins 30.5seconds') is None
    assert parse_duration('10 minuets 20 mins 30 mins') is None
