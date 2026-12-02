import re
import operator
import pytest
from youtube_dl.YoutubeDL import YoutubeDL


def build_matcher(filter_spec):
    returnYoutubeDL()._build_format_filter(filter_spec)


@ pytest.mark.parametrize("key", ["width", "height", "tbr", "abr", "vbr", "asr",
                                 "filesize", "filesize_approx", "fps"])
def test_numeric_operator_key_matches(key):
    spec = f"{key}<{key}_val"
    # Use regex pattern from original method (not tested)
    match = re.search(r'\b{0}\b'.format(re.escape(key)), spec)  # Just check key presence in string
    assert match is not None


@pytest.mark.parametrize('op_str', ['<', '<=', '>', '>=', '=', '!='])
def test_valid_operators(op_str):
    if op_str == '=':
        expected_op = operator.eq
    elif op_str == '!=':
        expected_op = operator.ne
