import re
import pytest
from bot.exts.fun.uwu import Uwu
from unittest.mock import MagicMock

def test_nyaify_count_zero():
    uwu = Uwu(MagicMock())
    input_str = "n a b"
    result = uwu._nyaify(input_str)
    assert result == "n a b"

def test_nyaify_count_one():
    uwu = Uwu(MagicMock())
    input_str = "n a b"
