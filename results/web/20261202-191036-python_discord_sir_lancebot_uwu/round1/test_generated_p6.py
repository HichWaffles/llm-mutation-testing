import re
import pytest
from bot.exts.fun.uwu import Uwu

REGEX_WORD_REPLACE = re.compile(r"(?<!w)[lr](?!w)")

def test_char_replace_l():
    uwu = Uwu(bot=None)
    result = uwu._char_replace("l")
    assert result == "w"

def test_char_replace_r():
    uwu = Uwu(bot=None)
    result = uwu._char_replace("r")
    assert result == "w"

def test_char_replace_wl():
    uwu = Uwu(bot=None)
    result = uwu._char_replace("wl")
    assert result == "wl"

def test_char_replace_lw():
    uwu = Uwu(bot=None)
    result = uwu._char_replace("l w")
    assert result == "w w"

def test_char_replace_lr():
    uwu = Uwu(bot=None)
    result = uwu._char_replace("lr")
    assert result == "ww"

def test_char_replace_ll():
    uwu = Uwu(bot=None)
    result = uwu._char_replace("ll")
    assert result == "ww"

def test_char_replace_llw():
    uwu = Uwu(bot=None)
    result = uwu._char_replace("llw")
    assert result == "wlw"

def test_char_replace_rw():
    uwu = Uwu(bot=None)
    result = uwu._char_replace("r w")
    assert result == "w w"

def test_char_replace_wlr():
    uwu = Uwu(bot=None)
    result = uwu._char_replace("wlr")
    assert result == "wlw"



def test_char_replace_ww():
    uwu = Uwu(bot=None)
    result = uwu._char_replace("ww")
    assert result == "ww"

def test_char_replace_wwl():
    uwu = Uwu(bot=None)
    result = uwu._char_replace("wwl")
    assert result == "wwl"

def test_char_replace_wwr():
    uwu = Uwu(bot=None)
    result = uwu._char_replace("wwr")
    # First two characters are 'w's, third is 'r'. Check if this 'r' matches:
    # Not preceded by 'w'? Previous character is 'w' → no. So it doesn't match regex. Thus remains as 'r'.
    assert result == "wwr"

def test_char_replace_wwlr():
    uwu = Uwu(bot=None)
    result = uwu._char_replace("wwlr")
    # The last 'r' might be replaced based on its position (not preceded by 'w', but let's see).
    # It depends on exact matching of the regex; original code may not replace anything here except for some cases.
    assert result == "wwlw"
