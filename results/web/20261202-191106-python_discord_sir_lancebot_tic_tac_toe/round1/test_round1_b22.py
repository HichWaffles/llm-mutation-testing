import pytest
from bot.exts.fun.tic_tac_toe import Game, Player, AI, check_win
from unittest.mock import MagicMock, AsyncMock
import discord
import random
import asyncio

@pytest.mark.asyncio
async def test_game_init_players_players():
    # Test with two Player instances
    # Create mock users with id attributes
    user1 = MagicMock(id=1)
    user2 = MagicMock(id=2)
    ctx = MagicMock()
    ctx.channel = MagicMock()
    players = [Player(user1, ctx, "X"), Player(user2, ctx, "O")]
    game = Game(players, ctx)
    assert game.players == players
    assert game.current == players[0]
    assert game.next == players[1]
    assert game.winner is None
    assert game.over is False
    assert game.canceled is False
    assert game.draw is False

@pytest.mark.asyncio
async def test_game_init_player_ai():
    # Test with one Player and one AI
    user1 = MagicMock(id=1)
    member2 = MagicMock(id=2)
    ctx = MagicMock()
    players = [Player(user1, ctx, "X"), AI(member2, "O")]
    game = Game(players, ctx)
    assert game.players == players
    assert game.current == players[0]
    assert game.next == players[1]
    assert game.winner is None
    assert game.over is False
    assert game.canceled is False
    assert game.draw is False

@pytest.mark.asyncio
async def test_game_init_ai_ai():
    # Test with two AI players
    member1 = MagicMock(id=1)
    member2 = MagicMock(id=2)
    players = [AI(member1, "X"), AI(member2, "O")]
    ctx = MagicMock()
    game = Game(players, ctx)
    assert game.players == players
    assert game.current == players[0]
    assert game.next == players[1]
    assert game.winner is None
    assert game.over is False
    assert game.canceled is False
    assert game.draw is False





