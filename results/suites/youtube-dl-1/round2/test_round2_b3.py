import pytest
import operator
import re
from youtube_dl.utils import _match_one, parse_filesize






def test_match_one_unary_operator_mutant_M24():
    assert _match_one('foo', {'foo': True}) is True




