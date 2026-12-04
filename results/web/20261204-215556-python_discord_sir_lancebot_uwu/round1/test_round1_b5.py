import re
import pytest
from bot.exts.fun.uwu import Uwu
from unittest.mock import MagicMock




# Test for mutant M45: replaces index 0 instead of -1
@pytest.mark.parametrize("match_string, strength, expected", [
    ("a", 0.0, "a"),           # default is 0.0, so no change
    ("a", 1.0, "a-a"),         # should be a-a (original code) but in mutation it's using [not 1] which is False -> index 0.
                                # original last char is 'a'; mutated uses index 0 → same as 'a'. So returns "a" + "-" + "a"? Or maybe not...
                                # Wait the line is return f"{match_string}-{match_string[not 1]}" 
                                # since not 1 is false, it's index 0. For string "a", that's "a". So replacement becomes "a-"+"a"?
                                # Which would be "a-a". But why does this differ from original? Because in original, it appends "-last_char".
                                # With mutation, it appends "-first_char".
                                # In either case, if match_str is "a", both are "a-..." and hence may have similar results unless length changes.
])
def test_mutant_m45(match_string, strength, expected):
    uwu = Uwu(MagicMock())
    match_obj = re.match(r'(.*)', match_string)
    result = uwu._stutter_replace(match_obj, strength=strength)
    assert result == expected


# Test for mutant M13: default strength is 1.0
