import pytest
import operator
import re
from youtube_dl.utils import _match_one, parse_filesize

def test_mutant_M10():
    # MUTANT M10: comparison_value = comparison_value.replace(r'\%s' % quote, quote)
    # This mutant replaces escape sequences in the comparison value, which should not change the behavior.
    assert _match_one('key=10', {'key': '10'}) == True








