import pytest
from youtube_dl.utils import _match_one, parse_filesize










def test_match_one_comparison_string_op_invalid():
    dct = {'name': 'abc'}
    with pytest.raises(ValueError):
        _match_one("name!=<", {})


