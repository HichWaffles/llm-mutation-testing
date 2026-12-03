import re
from youtube_dl.utils import parse_dfxp_time_expr

def test_parse_dfxp_time_expr_mutant_M1():
    assert parse_dfxp_time_expr('1:00:00') == 3600.0
    assert parse_dfxp_time_expr('1:00:00.00') == 3600.0
    assert parse_dfxp_time_expr('1:00:00.123') == 3600.123
    assert parse_dfxp_time_expr('1:00:00.999') == 3600.999
    assert parse_dfxp_time_expr('1:00:00.000') == 3600.0

def test_parse_dfxp_time_expr_mutant_M2():
    assert parse_dfxp_time_expr('1:00:00') == 3600.0
    assert parse_dfxp_time_expr('1:00:00.00') == 3600.0
    assert parse_dfxp_time_expr('1:00:00.123') == 3600.123
    assert parse_dfxp_time_expr('1:00:00.999') == 3600.999
    assert parse_dfxp_time_expr('1:00:00.000') == 3600.0
