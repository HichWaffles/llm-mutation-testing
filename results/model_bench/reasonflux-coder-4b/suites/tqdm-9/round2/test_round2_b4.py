import pytest
from tqdm._tqdm import format_sizeof, tqdm

def test_m31():
    num = 2.1
    suffix = ''
    result = format_sizeof(num, suffix)
    assert result == '2.10'

def test_m32():
    num = 2.1
    suffix = ''
    result = format_sizeof(num, suffix)
    assert result == '2.10'
