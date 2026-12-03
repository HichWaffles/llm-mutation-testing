import pytest
from youtube_dl.utils import _match_one



def test_match_one_unsupported_operator():
    with pytest.raises(ValueError) as exc_info:
        _match_one('size:100Z', {'size': 100})
    assert str(exc_info.value) == 'Invalid filter part \'size:100Z\''


