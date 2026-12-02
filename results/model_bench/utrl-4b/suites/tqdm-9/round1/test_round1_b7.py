import pytest
from tqdm._tqdm import format_sizeof
from tqdm import tqdm
import sys

def test_format_sizeof_1():
    # Test num=1, suffix=''
    expected = '1.00'
    result = format_sizeof(1, '')
    assert result == expected

def test_format_sizeof_2():
    # Test num=1, suffix='B'
    expected = '1.00B'
    result = format_sizeof(1, 'B')
    assert result == expected

def test_format_sizeof_3():
    # Test num=2, suffix=''
    expected = '2.00'
    result = format_sizeof(2, '')
    assert result == expected




def test_format_sizeof_7():
    # Test num=1000, suffix=''
    expected = '1.00K'
    result = format_sizeof(1000, '')
    assert result == expected

def test_format_sizeof_8():
    # Test num=1000, suffix='B'
    expected = '1.00KB'
    result = format_sizeof(1000, 'B')
    assert result == expected






def test_format_sizeof_14():
    # Test num=1024*1024*1024*1024*1024, suffix=''
    expected = '1.00PB'
