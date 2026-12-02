import pytest
from tqdm._tqdm import format_sizeof
from tqdm import tqdm
import sys


def test_format_sizeof():
    # Test cases based on numbers and expected formats
    # num = 0 (but according to docstring >=1)
    assert format_sizeof(0, '') == '0.00'
    
    # num = 1, suffix ''
    assert format_sizeof(1, '') == '1.00'
    
    # num = 2, suffix ''
    assert format_sizeof(2, '') == '2.00'
    
    # num = 3, suffix ''
    assert format_sizeof(3, '') == '3.00'
    
    # num = 4, suffix ''
    assert format_sizeof(4, '') == '4.00'
    
    # num = 5, suffix ''
    assert format_sizeof(5, '') == '5.00'
    
    # num = 6, suffix ''
    assert format_sizeof(6, '') == '6.00'
    
    # num = 7, suffix ''
