import pytest
from unittest.mock import MagicMock
from bot.exts.fun.uwu import Uwu

def test_init_sets_bot_attribute():
    bot = MagicMock()
    uwu = Uwu(bot=bot)
    assert uwu.bot is bot

def test_init_does_not_raise_exception():
    bot = MagicMock()
    Uwu(bot=bot)
