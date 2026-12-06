import pytest
from bot.exts.fun.tic_tac_toe import AI, check_win
import random
import discord
from unittest.mock import MagicMock

# Mocking the Emojis and other dependencies for testing
# Since the actual code uses Emojis, but we don't have that, we'll assume that the number emojis are present
# and that the board is checked for them.

@pytest.fixture
def mock_board():
    return {i: '' for i in range(1, 10)}

@pytest.fixture
def ai_instance():
    # Create an AI instance with dummy bot_user and symbol
    bot_user = MagicMock(spec=discord.Member)
    symbol = 'X'
    return AI(bot_user=bot_user, symbol=symbol)

