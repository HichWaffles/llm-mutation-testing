import pytest
from unittest.mock import MagicMock, AsyncMock
from bot.exts.fun.tic_tac_toe import Game, Player, AI, Emojis

@pytest.mark.asyncio
async def test_game_init_players_players():
    ctx = MagicMock()
    player1 = MagicMock()
    player2 = MagicMock()
    players = [player1, player2]
    game = Game(players, ctx)
    assert game.players == players
    assert game.ctx == ctx
    assert game.channel == ctx.channel
    assert len(game.board) == 9
    for i in range(1, 10):
        assert i in game.board
    assert game.current == players[0]
    assert game.next == players[1]
    assert game.winner is None
    assert game.loser is None
    assert not game.over
    assert not game.canceled
    assert not game.draw

@pytest.mark.asyncio
async def test_game_init_player_ai():
    ctx = MagicMock()
    player = MagicMock()
    ai = AI(bot_user=MagicMock(), symbol="X")
    players = [player, ai]
    game = Game(players, ctx)
    assert game.players == players
    assert game.ctx == ctx
    assert game.channel == ctx.channel
    assert len(game.board) == 9
    for i in range(1, 10):
        assert i in game.board
    assert game.current == players[0]
    assert game.next == players[1]
    assert game.winner is None
    assert game.loser is None
    assert not game.over
    assert not game.canceled
    assert not game.draw

@pytest.mark.asyncio
async def test_game_init_ai_ai():
    ctx = MagicMock()
    ai1 = AI(bot_user=MagicMock(), symbol="O")
    ai2 = AI(bot_user=MagicMock(), symbol="X")
    players = [ai1, ai2]
    game = Game(players, ctx)
    assert game.players == players
    assert game.ctx == ctx
    assert game.channel == ctx.channel
    assert len(game.board) == 9
    for i in range(1, 10):
        assert i in game.board
    assert game.current == players[0]
    assert game.next == players[1]
    assert game.winner is None
    assert game.loser is None
    assert not game.over
    assert not game.canceled
    assert not game.draw

@pytest.mark.asyncio
async def test_game_init_one_player():
    ctx = MagicMock()
    player = MagicMock()
