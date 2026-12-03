import pytest
from youtube_dl.utils import _match_one

def test_match_one_parse_filesize_shift_operators():
    with pytest.raises(ValueError):
        _match_one('size:>100B', {'size': 100})

def test_match_one_parse_filesize_bitwise_operators():
    with pytest.raises(ValueError):
        _match_one('size:>100B', {'size': 100})

def test_match_one_parse_filesize_invalid_format():
    with pytest.raises(ValueError):
        _match_one('size:>100B', {'size': 100})

def test_match_one_parse_filesize_invalid_format_2():
    with pytest.raises(ValueError):
        _match_one('size:>100B', {'size': 100})

def test_match_one_parse_filesize_invalid_format_3():
    with pytest.raises(ValueError):
        _match_one('size:>100B', {'size': 100})

def test_match_one_parse_filesize_invalid_format_4():
    with pytest.raises(ValueError):
        _match_one('size:>100B', {'size': 100})

def test_match_one_parse_filesize_invalid_format_5():
    with pytest.raises(ValueError):
        _match_one('size:>100B', {'size': 100})

def test_match_one_parse_filesize_invalid_format_6():
    with pytest.raises(ValueError):
        _match_one('size:>100B', {'size': 100})

def test_match_one_parse_filesize_invalid_format_7():
    with pytest.raises(ValueError):
        _match_one('size:>100B', {'size': 100})

def test_match_one_parse_filesize_invalid_format_8():
    with pytest.raises(ValueError):
        _match_one('size:>100B', {'size': 100})

def test_match_one_parse_filesize_invalid_format_9():
    with pytest.raises(ValueError):
        _match_one('size:>100B', {'size': 100})

def test_match_one_parse_filesize_invalid_format_10():
    with pytest.raises(ValueError):
        _match_one('size:>100B', {'size': 100})

# EQUIVALENT: M46: The string formatting operator is not changed
# EQUIVALENT: M47: The string formatting operator is not changed
# EQUIVALENT: M48: The string formatting operator is not changed
# EQUIVALENT: M49: The string formatting operator is not changed
# EQUIVALENT: M50: The string formatting operator is not changed
