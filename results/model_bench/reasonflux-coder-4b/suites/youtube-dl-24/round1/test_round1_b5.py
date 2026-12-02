import pytest
from youtube_dl.utils import _match_one, parse_filesize


def test_match_one_invalid_intval_group():
    # Test scenario where 'intval' is not present (mutant M49)
    filter_part = r'some_key ?'
    dct = {'some_key': 123}
    
    with pytest.raises(ValueError):
        _match_one(filter_part, dct)




def test_parse_filesize_b_vs_B():
    assert parse_filesize('5b') == 5 * 1024 ** 0
    assert parse_filesize('5B') == 5 * 1024 ** 0




def test_compare_string_with_op_eq():
    data = {'a': 'abc'}
    result = _match_one('a==xyz', data)
    assert not result
