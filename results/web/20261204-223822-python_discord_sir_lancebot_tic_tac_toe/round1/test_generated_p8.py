from unittest.mock import MagicMock, AsyncMock
import pytest
from bot.exts.fun.tic_tac_toe import Game
from bot.exts.fun.tic_tac_toe import Player, AI
from bot.exts.fun.tic_tac_toe import Emojis

class TestGameInit:
    @pytest.mark.asyncio
    async def test_init_players(self):
        players = [MagicMock(), MagicMock()]
        ctx = MagicMock()
        game = Game(players, ctx)
        assert game.players == players

    @pytest.mark.asyncio
    async def test_init_ctx(self):
        ctx = MagicMock()
        game = Game([MagicMock(), MagicMock()], ctx)
        assert game.ctx is ctx

    @pytest.mark.asyncio
    async def test_init_channel(self):
        ctx = MagicMock()
        ctx.channel = MagicMock()
        game = Game([MagicMock(), MagicMock()], ctx)
        assert game.channel is ctx.channel

    @pytest.mark.asyncio
    async def test_init_board_keys(self):
        ctx = MagicMock()
        game = Game([MagicMock(), MagicMock()], ctx)
        board = game.board
        assert sorted(board.keys()) == list(range(1, 10))

    @pytest.mark.asyncio
    async def test_init_current_player(self):
        players = [MagicMock(), MagicMock()]
        ctx = MagicMock()
        game = Game(players, ctx)
        assert game.current is players[0]

    @pytest.mark.asyncio
    async def test_init_next_player(self):
        players = [MagicMock(), MagicMock()]
        ctx = MagicMock()
        game = Game(players, ctx)
        assert game.next is players[1]

    @pytest.mark.asyncio
    async def test_init_winner(self):
        players = [MagicMock(), MagicMock()]
        ctx = MagicMock()
        game = Game(players, ctx)
        assert game.winner is None

    @pytest.mark.asyncio
    async def test_init_loser(self):
        players = [MagicMock(), MagicMock()]
        ctx = MagicMock()
        game = Game(players, ctx)
        assert game.loser is None

    @pytest.mark.asyncio
    async def test_init_over(self):
        players = [MagicMock(), MagicMock()]
        ctx = MagicMock()
        game = Game(players, ctx)
        assert game.over is False

    @pytest.mark.asyncio
    async def test_init_canceled(self):
        players = [MagicMock(), MagicMock()]
        ctx = MagicMock()
        game = Game(players, ctx)
        assert game.canceled is False

    @pytest.mark.asyncio
    async def test_init_draw(self):
        players = [MagicMock(), MagicMock()]
        ctx = MagicMock()
        game = Game(players, ctx)
        assert game.draw is False
