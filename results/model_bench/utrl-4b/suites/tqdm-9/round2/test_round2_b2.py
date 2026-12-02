import pytest
from tqdm._tqdm import format_sizeof
import sys

def test_format_sizeof_1():
    # Test num=1, suffix=''
    result = format_sizeof(1, '')
    expected = '1.00'
    assert result == expected

def test_format_sizeof_2():
    # Test num=2, suffix=''
    result = format_sizeof(2, '')
    expected = '2.00'
    assert result == expected

def test_format_sizeof_3():
    # Test num=9, suffix=''
    result = format_sizeof(9, '')
    expected = '9.00'
    assert result == expected





def test_format_sizeof_8():
    # Test num=100, suffix=''
    result = format_sizeof(100, '')
    expected = '100'
    assert result == expected

def test_format_sizeof_9():
    # Test num=101, suffix=''
    result = format_sizeof(101, '')
    expected = '101'
    assert result == expected


















