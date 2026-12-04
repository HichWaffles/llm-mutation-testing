import re
import pytest
from bot.exts.fun.uwu import Uwu
from unittest.mock import MagicMock

def test_nyaify_n_a_b_count_zero():
    uwu = Uwu(MagicMock())
    result = uwu._nyaify("n a b")
    assert result == "n a b"



def test_nyaify_n_a_t_count_zero():
    uwu = Uwu(MagicMock())
    result = uwu._nyaify("n a t")
    assert result == "n a t"



def test_nyaify_n_e_t_count_zero():
    uwu = Uwu(MagicMock())
    result = uwu._nyaify("n e t")
    assert result == "n e t"

