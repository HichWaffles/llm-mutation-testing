import pytest
from bot.exts.fun.tic_tac_toe import Game, check_win, Emojis, Player
from unittest.mock import AsyncMock, MagicMock, patch
import discord

class TestGamePlay:
    @pytest.fixture
    def mock_ctx(self):
        return MagicMock()

    @pytest.fixture
    def mock_board(self):
        return MagicMock()

    @pytest.fixture
    def mock_message(self):
        return MagicMock()

    @pytest.fixture
    def mock_game(self, mock_ctx, mock_board, mock_message):
        players = [Player(discord.User(id=1), mock_ctx, 'X'), Player(discord.User(id=2), mock_ctx, 'O')]
        game = Game(players, mock_ctx)
        game.board = {1: 'X', 2: 'O', 3: 'X', 4: 'O', 5: 'X', 6: 'O', 7: 'X', 8: 'O', 9: 'X'}
        game.current = players[0]
        game.next = players[1]
        game.ctx = mock_ctx
        game.board = mock_board
        game.msg = mock_message
        return game







