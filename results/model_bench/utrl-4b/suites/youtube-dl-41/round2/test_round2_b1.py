import re
from youtube_dl.utils import unified_strdate
import datetime
import email.utils

def test_unified_strdate_mutation_m1():
    # Test with a date string that should be parsed by the original code
    # Original code uses "%d %B %Y" format, mutant changes it to "XX%d %B %YXX"
    # The original code can parse "5 April 2023" with the original format
    # Mutant's code may not parse it correctly, leading to different result
    date_str = "5 April 2023"
    result = unified_strdate(date_str)
    # Original code should return "20230405"
    assert result == "20230405"

def test_unified_strdate_mutation_m2():
    # Test with "5 April 2023" which should be parsed by original code's "%d %B %Y"
    # Mutant changes it to "%d %b %y", which may not match, but other formats may
    date_str = "5 April 2023"
    result = unified_strdate(date_str)
    assert result == "20230405"

def test_unified_strdate_mutation_m3():
    # Test with "5 April 2023" parsed by original code's "%d %B %Y"
    # Mutant changes to "%D %B %Y" (which is not a valid format, but original code may not use it)
    date_str = "5 April 2023"
    result = unified_strdate(date_str)
    assert result == "20230405"
