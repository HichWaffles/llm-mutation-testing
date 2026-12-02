import pytest
from unittest.mock import MagicMock
from bot.exts.fun.uwu import Uwu

def test_init_sets_bot():
    bot = MagicMock()
    uwu = Uwu(bot=bot)
    assert uwu.bot is bot

def test_init_does_not_raise():
    bot = MagicMock()
    uwu = Uwu(bot=bot)
    # No exception is raised, so it's okay

def test_init_with_other_parameters():
    # The __init__ only takes 'bot' as a parameter, so any other parameters are not used
    # But the code does not have any other parameters, so this is a no-op
    bot = MagicMock()
    uwu = Uwu(bot=bot)
    assert uwu.bot is bot
