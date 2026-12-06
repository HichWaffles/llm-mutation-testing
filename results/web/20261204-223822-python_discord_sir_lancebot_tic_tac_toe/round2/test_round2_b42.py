import pytest
from bot.exts.fun.tic_tac_toe import TicTacToe, check_win, Emojis
from unittest.mock import AsyncMock, MagicMock, patch
import discord
from discord.ext import commands

@pytest.fixture
def mock_context():
    return MagicMock(spec=commands.Context)

@pytest.fixture
def mock_game():
    return MagicMock()

@pytest.fixture
def mock_game_over():
    game = MagicMock()
    game.over = True
    return game

@pytest.fixture
def mock_opponent():
    return MagicMock(spec=discord.User)

@pytest.fixture
def mock_ai_player():
    return MagicMock(spec=discord.Member)

@pytest.fixture
def mock_ai():
    return MagicMock(spec=AI)

@pytest.fixture
def mock_player():
    return MagicMock(spec=Player)

@pytest.fixture
def mock_bot():
    return MagicMock(spec=discord.Member)





