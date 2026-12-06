import pytest
from bot.exts.fun.tic_tac_toe import Game, check_win
from unittest.mock import AsyncMock, MagicMock, patch
from discord import Message, Embed, Reaction, User, Emoji





@pytest.mark.asyncio
async def test_game_initial_players_are_set_correctly():
    ctx = MagicMock()
    players = [MagicMock(), MagicMock()]
    game = Game(players=players, ctx=ctx)
    assert game.players == players

@pytest.mark.asyncio
async def test_game_initial_current_and_next_players():
    ctx = MagicMock()
    players = [MagicMock(), MagicMock()]
    game = Game(players=players, ctx=ctx)
    assert game.current is players[0]
    assert game.next is players[1]

@pytest.mark.asyncio
async def test_game_initial_winner_is_none():
    ctx = MagicMock()
    players = [MagicMock(), MagicMock()]
    game = Game(players=players, ctx=ctx)
    assert game.winner is None

@pytest.mark.asyncio
async def test_game_initial_over_is_false():
    ctx = MagicMock()
    players = [MagicMock(), MagicMock()]
    game = Game(players=players, ctx=ctx)
    assert not game.over

@pytest.mark.asyncio
async def test_game_initial_canceled_is_false():
    ctx = MagicMock()
    players = [MagicMock(), MagicMock()]
    game = Game(players=players, ctx=ctx)
    assert not game.canceled

@pytest.mark.asyncio
async def test_game_initial_draw_is_false():
    ctx = MagicMock()
    players = [MagicMock(), MagicMock()]
    game = Game(players=players, ctx=ctx)
    assert not game.draw


@pytest.mark.asyncio
async def test_game_initial_board_keys_are_1_to_9():
    ctx = MagicMock()
    players = [MagicMock(), MagicMock()]
    game = Game(players=players, ctx=ctx)
    assert set(game.board.keys()) == {1, 2, 3, 4, 5, 6, 7, 8, 9}

