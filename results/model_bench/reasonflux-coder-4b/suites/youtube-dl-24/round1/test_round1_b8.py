import pytest
from youtube_dl.utils import _match_one, parse_filesize






def test_match_one_comparison_string_with_incorrect_operator():
    # Check ValueError when using '>' on string value
    dct = {"test": "abc"}
    filter_part = "test>5"
    with pytest.raises(ValueError, match=r"Operator > does not support"):
        _match_one(filter_part, dct)












# EQUIVALENT: M80: trying access non-existent key in regex groups leads to KeyError (tested above)
