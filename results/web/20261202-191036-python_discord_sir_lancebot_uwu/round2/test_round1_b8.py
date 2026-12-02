import pytest
import re
from unittest.mock import MagicMock

class Uwu:
    def __init__(self, bot: MagicMock):
        self.bot = bot

    def _nyaify(self, input_string: str) -> str:
        """Nyaifies a string by adding a 'y' between an 'n' and a vowel."""
        REGEX_NYA = re.compile(r"n([aeou][^aeiou])")
        SUBSTITUTE_NYA = r"ny\1"
        return REGEX_NYA.sub(SUBSTITUTE_NYA, input_string, 0)






def test_nyaify_noo_original():
    bot = MagicMock()
    uwu = Uwu(bot)
    result = uwu._nyaify("noo")
    assert result == "noo"

def test_nyaify_noox_original():
    bot = MagicMock()
    uwu = Uwu(bot)
    result = uwu._nyaify("noox")
    assert result == "noox"

def test_nyaify_noox_with_rest_original():
    bot = MagicMock()
    uwu = Uwu(bot)
    result = uwu._nyaify("noox with rest")
    assert result == "noox with rest"


