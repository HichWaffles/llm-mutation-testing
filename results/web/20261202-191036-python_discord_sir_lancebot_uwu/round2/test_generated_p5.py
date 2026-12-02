import pytest
from unittest.mock import MagicMock
from bot.exts.fun.uwu import Uwu, WORD_REPLACE

@pytest.fixture
def bot():
    return MagicMock()

@pytest.fixture
def uwu(bot):
    return Uwu(bot)

def test_word_replace_small(uwu):
    input_str = "small"
    expected = "smol"
    assert uwu._word_replace(input_str) == expected

def test_word_replace_cute(uwu):
    input_str = "cute"
    expected = "kawaii~"
    assert uwu._word_replace(input_str) == expected

def test_word_replace_fluff(uwu):
    input_str = "fluff"
    expected = "floof"
    assert uwu._word_replace(input_str) == expected
