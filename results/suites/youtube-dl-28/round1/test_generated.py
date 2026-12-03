import pytest
import re
from youtube_dl.utils import _htmlentity_transform
from youtube_dl.compat import compat_html_entities, compat_chr

def test_known_non_numeric_entity():
    assert _htmlentity_transform('amp') == '&'

def test_numeric_entity_decimal():
    assert _htmlentity_transform('#38') == '&'

def test_numeric_entity_hex():
    assert _htmlentity_transform('#x26') == '&'


def test_invalid_hex_entity():
    assert _htmlentity_transform('#xZZ') == '&#xZZ;'

def test_invalid_decimal_entity():
    assert _htmlentity_transform('#ZZ') == '&#ZZ;'


def test_leading_space():
    assert _htmlentity_transform(' #38') == '& #38;'






















