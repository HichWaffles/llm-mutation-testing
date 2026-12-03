import re
from youtube_dl.utils import parse_dfxp_time_expr

def test_parse_dfxp_time_expr_empty_string():
    assert parse_dfxp_time_expr("") is None

def test_parse_dfxp_time_expr_seconds():
    assert parse_dfxp_time_expr("10") == 10.0
    assert parse_dfxp_time_expr("10.5") == 10.5


def test_parse_dfxp_time_expr_hours_minutes_seconds():
    assert parse_dfxp_time_expr("1:20:30") == 4830.0
    assert parse_dfxp_time_expr("1:20:30.5") == 4830.5

def test_parse_dfxp_time_expr_leading_zeroes():
    assert parse_dfxp_time_expr("01:02:03") == 3723.0
    assert parse_dfxp_time_expr("01:02:03.4") == 3723.4


def test_parse_dfxp_time_expr_negative_values():
    assert parse_dfxp_time_expr("-1:20") is None
    assert parse_dfxp_time_expr("-1:20.5") is None
    assert parse_dfxp_time_expr("-1:20:30") is None
    assert parse_dfxp_time_expr("-1:20:30.5") is None

def test_parse_dfxp_time_expr_large_values():
    assert parse_dfxp_time_expr("1000000:00:00") == 3600000000.0
    assert parse_dfxp_time_expr("1000000:00:00.5") == 3600000000.5

def test_parse_dfxp_time_expr_edge_cases():
    assert parse_dfxp_time_expr("0:00:00") == 0.0
    assert parse_dfxp_time_expr("0:00:00.0") == 0.0
    assert parse_dfxp_time_expr("0:00:01") == 1.0
    assert parse_dfxp_time_expr("0:01:00") == 60.0
    assert parse_dfxp_time_expr("1:00:00") == 3600.0

def test_parse_dfxp_time_expr_none_input():
    assert parse_dfxp_time_expr(None) is None

def test_parse_dfxp_time_expr_empty_string_branch():
    assert parse_dfxp_time_expr("") is None
