import pytest
from tqdm._tqdm import format_sizeof, tqdm


def test_format_sizeof_2():
    assert format_sizeof(1000) == '1.00K'

def test_format_sizeof_3():
    assert format_sizeof(1000000) == '1.00M'

def test_format_sizeof_4():
    assert format_sizeof(1000000000) == '1.00G'

def test_format_sizeof_5():
    assert format_sizeof(1000000000000) == '1.00T'

def test_format_sizeof_6():
    assert format_sizeof(1000000000000000) == '1.00P'

def test_format_sizeof_7():
    assert format_sizeof(1000000000000000000) == '1.00E'

def test_format_sizeof_8():
    assert format_sizeof(1000000000000000000000) == '1.00Z'





def test_format_sizeof_13():
    assert format_sizeof(1000, 'B') == '1.00KB'

def test_format_sizeof_14():
    assert format_sizeof(1000000, 'B') == '1.00MB'

def test_format_sizeof_15():
    assert format_sizeof(1000000000, 'B') == '1.00GB'

def test_tqdm_len_1():
    class TestTqdm(tqdm):
        def __init__(self, iterable=None, total=None):
            self.iterable = [1, 2, 3]
            self.total = 3
    t = TestTqdm()
    assert len(t) == 3

def test_tqdm_len_2():
    class TestTqdm(tqdm):
        def __init__(self, iterable=None, total=None):
            self.iterable = None
            self.total = 5
    t = TestTqdm()
    assert len(t) == 5

def test_tqdm_len_3():
    class TestTqdm(tqdm):
        def __init__(self, iterable=None, total=None):
            self.iterable = []
            self.total = 0
    t = TestTqdm()
    assert len(t) == 0
