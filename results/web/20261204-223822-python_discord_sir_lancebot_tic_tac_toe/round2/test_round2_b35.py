import pytest
from bot.exts.fun.tic_tac_toe import Game, check_win, Player
from unittest.mock import AsyncMock, MagicMock, patch
import discord


@pytest.mark.asyncio
async def test_game_initial_players_are_set_correctly():
    ctx = MagicMock()
    players = [Player(MagicMock(id=1), ctx, "X"), Player(MagicMock(id=2), ctx, "O")]
    game = Game(players, ctx)
    assert game.current is players[0]
    assert game.next is players[1]

@pytest.mark.asyncio
async def test_game_initial_winner_is_none():
    ctx = MagicMock()
    players = [Player(MagicMock(id=1), ctx, "X"), Player(MagicMock(id=2), ctx, "O")]
    game = Game(players, ctx)
    assert game.winner is None
    assert not game.over
    assert not game.canceled
    assert not game.draw

@pytest.mark.asyncio
async def test_game_initial_over_is_false():
    ctx = MagicMock()
    players = [Player(MagicMock(id=1), ctx, "X"), Player(MagicMock(id=2), ctx, "O")]
    game = Game(players, ctx)
    assert not game.over

@pytest.mark.asyncio
async def test_game_initial_canceled_is_false():
    ctx = MagicMock()
    players = [Player(MagicMock(id=1), ctx, "X"), Player(MagicMock(id=2), ctx, "O")]
    game = Game(players, ctx)
    assert not game.canceled

@pytest.mark.asyncio
async def test_game_initial_draw_is_false():
    ctx = MagicMock()
    players = [Player(MagicMock(id=1), ctx, "X"), Player(MagicMock(id=2), ctx, "O")]
    game = Game(players, ctx)
    assert not game.draw



@pytest.mark.asyncio
async def test_game_play_send_announce_message():
    ctx = MagicMock()
    ctx.send = AsyncMock()
