import pytest
import re
from unittest.mock import MagicMock, AsyncMock

class Uwu:
    def __init__(self, bot: MagicMock):
        self.bot = bot

    def _nyaify(self, input_string: str) -> str:
        """Nyaifies a string by adding a 'y' between an 'n' and a vowel."""
        return re.compile(r"n([aeou][^aeiou])").sub(lambda m: "ny" + m.group(1), input_string, 0)

def test_nyaify_no_match():
    uwu = Uwu(MagicMock())
    result = uwu._nyaify("n")
    assert result == "n"

def test_nyaify_na():
    uwu = Uwu(MagicMock())
    result = uwu._nyaify("na")
    assert result == "na"

def test_nyaify_nab():
    uwu = Uwu(MagicMock())
    result = uwu._nyaify("nab")
    assert result == "nyab"

def test_nyaify_nac():
    uwu = Uwu(MagicMock())
    result = uwu._nyaify("nac")
    assert result == "nyac"

def test_nyaify_nec():
    uwu = Uwu(MagicMock())
    result = uwu._nyaify("nec")
    assert result == "nyec"

def test_nyaify_nep():
    uwu = Uwu(MagicMock())
    result = uwu._nyaify("nep")
    assert result == "nyep"

def test_nyaify_nor():
    uwu = Uwu(MagicMock())
    result = uwu._nyaify("nor")
    assert result == "nyor"

def test_nyaify_nob():
    uwu = Uwu(MagicMock())
    result = uwu._nyaify("nob")
    assert result == "nyob"

def test_nyaify_nop():
    uwu = Uwu(MagicMock())
    result = uwu._nyaify("nop")
    assert result == "nyop"

def test_nyaify_noo():
    uwu = Uwu(MagicMock())
    result = uwu._nyaify("noo")
    assert result == "noo"

def test_nyaify_noox():
    uwu = Uwu(MagicMock())
    result = uwu._nyaify("noox")
    assert result == "noox"

def test_nyaify_noox_with_rest():
    uwu = Uwu(MagicMock())
    result = uwu._nyaify("nooxabc")
    assert result == "nooxabc"

def test_nyaify_napple():
    uwu = Uwu(MagicMock())
    result = uwu._nyaify("napple")
    assert result == "nyapple"

def test_nyaify_norange():
    uwu = Uwu(MagicMock())
    result = uwu._nyaify("norange")
    assert result == "nyorange"

def test_nyaify_norange_with_rest():
    uwu = Uwu(MagicMock())
    result = uwu._nyaify("norangeabc")
    assert result == "nyorangeabc"

def test_nyaify_nas():
    uwu = Uwu(MagicMock())
    result = uwu._nyaify("nas")
    assert result == "nyas"
