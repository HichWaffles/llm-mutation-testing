import pytest
from datetime import datetime
from hypothesis import given, strategies as st
from youtube_dl.utils import unified_strdate

def test_unified_strdate_mutant_M61():
    result = unified_strdate('2023-04-30T12:34:56.789012Z')
    assert result == '20230430'

def test_unified_strdate_mutant_M62():
    result = unified_strdate('2023-04-30T12:34:56.7890120Z')
    assert result == '20230430'



def test_unified_strdate_mutant_M65():
    result = unified_strdate('XX2023-04-30T12:34:56XX')
    assert result is None


def test_unified_strdate_mutant_M67():
    result = unified_strdate('2023-04-30T12:34:56')
    assert result == '20230430'

def test_unified_strdate_mutant_M68():
    result = unified_strdate('XX2023-04-30T12:34:56.789XX')
    assert result is None



@given(st.text())
def test_unified_strdate_invalid_input(value):
    assert unified_strdate(value) is None
