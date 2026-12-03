import pytest
from datetime import datetime
from hypothesis import given, strategies as st
from youtube_dl.utils import unified_strdate

def test_unified_strdate_mutant_M111():
    assert unified_strdate('2023-10-05T12:34:56Z') == '20231005'


def test_unified_strdate_mutant_M113():
    assert unified_strdate('2023-10-05T12:34:56Z') == '20231005'

def test_unified_strdate_mutant_M114():
    assert unified_strdate('2023-10-05T12:34:56Z') == '20231005'

def test_unified_strdate_mutant_M115():
    assert unified_strdate('2023-10-05T12:34:56Z') == '20231005'


def test_unified_strdate_mutant_M117():
    assert unified_strdate(None) is None

def test_unified_strdate_mutant_M118():
    assert unified_strdate('2023-10-05T12:34:56Z') == '20231005'

def test_unified_strdate_mutant_M119():
    assert unified_strdate('2023-10-05T12:34:56Z', day_first=False) == '20231005'

