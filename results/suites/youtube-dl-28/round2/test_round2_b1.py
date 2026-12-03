import pytest
import re
from youtube_dl.utils import _htmlentity_transform
from youtube_dl.compat import compat_html_entities, compat_chr

def test_known_non_numeric_entity():
    assert _htmlentity_transform('amp') == compat_chr(38)

def test_numeric_entity_hex():
    assert _htmlentity_transform('#x1F600') == compat_chr(0x1F600)

def test_numeric_entity_dec():
    assert _htmlentity_transform('#12345') == compat_chr(12345)




def test_mutant_M1():
    # Mutant M1 changes the regex to accept 'x' in any case
    assert _htmlentity_transform('#x1F600') == compat_chr(0x1F600)


