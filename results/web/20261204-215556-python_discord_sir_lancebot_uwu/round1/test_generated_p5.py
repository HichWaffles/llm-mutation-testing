import pytest
from unittest.mock import MagicMock

from bot.exts.fun.uwu import Uwu, WORD_REPLACE


@pytest.mark.parametrize("input_string, expected_output", [
    ("small", "smol"),
    ("cute", "kawaii~"),
    ("fluff", "floof"),
    ("love", "luv"),
    ("stupid", "baka"),
    ("idiot", "baka"),
    ("what", "nani"),
    ("meow", "nya~"),
    ("roar", "rawrr~"),
    ("I love you", "I luv you"),
    ("I love stupid", "I luv baka"),
    ("cute small", "kawaii~ smol"),
    ("small cute", "smol kawaii~"),
    ("what meow", "nani nya~"),
    ("roar meow", "rawrr~ nya~"),
    ("stupid idiot", "baka baka"),
    ("hello", "hello"),
    ("small small", "smol smol"),  # Corrected expected output
    ("small fluff", "smol floof"),
    ("fluff small", "floof smol"),
    ("meow small", "nya~ smol"),
    ("small meow", "smol nya~"),
])
def test_word_replace(input_string, expected_output):
    uwu = Uwu(bot=MagicMock())
    result = uwu._word_replace(input_string)
    assert result == expected_output
