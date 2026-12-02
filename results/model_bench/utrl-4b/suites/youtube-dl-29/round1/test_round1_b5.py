import re
import datetime
import email
from unittest.mock import patch
import pytest
from youtube_dl.utils import unified_strdate

def test_unified_strdate_m41():
    # Mutant M41 changes %Y-%m-%dT%H:%M:%S.%f0Z to %Y-%M-%DT%H:%M:%S.%F0Z
    # Original code can parse "2023-12-05T12:34:56.789000Z" correctly
    date_str = "2023-12-05T12:34:56.789000Z"
    result = unified_strdate(date_str)
    assert result == "20231205"

def test_unified_strdate_m42():
    # Mutant M42 changes %Y-%m-%dT%H:%M:%S to XX%Y-%m-%dT%H:%M:%SXX
    # Original code can parse "2023-12-05T12:34:56" correctly
    date_str = "2023-12-05T12:34:56"
    result = unified_strdate(date_str)
    assert result == "20231205"

def test_unified_strdate_m43():
    # Mutant M43 changes %Y-%m-%dT%H:%M:%S to %y-%m-%dt%h:%m:%s
    # Original code can parse "2023-12-05T12:34:56" correctly
    date_str = "2023-12-05T12:34:56"
    result = unified_strdate(date_str)
    assert result == "20231205"

def test_unified_strdate_m44():
    # Mutant M44 changes %Y-%m-%dT%H:%M:%S to %Y-%M-%DT%H:%M:%S
    # Original code can parse "2023-12-05T12:34:56" correctly
    date_str = "2023-12-05T12:34:56"
    result = unified_strdate(date_str)
    assert result == "20231205"

def test_unified_strdate_m45():
    # Mutant M45 changes %Y-%m-%dT%H:%M:%S.%f to XX%Y-%m-%dT%H:%M:%S.%fXX
    # Original code can parse "2023-12-05T12:34:56.789" correctly
    date_str = "2023-12-05T12:34:56.789"
    result = unified_strdate(date_str)
    assert result == "20231205"
