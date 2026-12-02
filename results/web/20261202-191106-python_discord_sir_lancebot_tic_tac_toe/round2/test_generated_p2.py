import pytest
from unittest.mock import MagicMock
from bot.exts.fun.tic_tac_toe import Player
import discord
import discord.ext.commands

def test_player_init_user():
    user = MagicMock()
    ctx = MagicMock()
    symbol = 'X'
    player = Player(user, ctx, symbol)
    assert player.user is user


def test_player_init_ctx():
    user = MagicMock()
    ctx = MagicMock()
    symbol = 'O'
    player = Player(user, ctx, symbol)
    assert player.ctx is ctx


def test_player_init_symbol():
    user = MagicMock()
    ctx = MagicMock()
    symbol = 'Y'
    player = Player(user, ctx, symbol)
    assert player.symbol == symbol


def test_player_init_with_empty_symbol():
    user = MagicMock()
    ctx = MagicMock()
    symbol = ''
    player = Player(user, ctx, symbol)
    assert player.symbol == ''


def test_player_init_with_number_symbol():
    user = MagicMock()
    ctx = MagicMock()
    symbol = '1'
    player = Player(user, ctx, symbol)
    assert player.symbol == '1'


def test_player_init_with_special_characters():
    user = MagicMock()
    ctx = MagicMock()
    symbol = '@#'
    player = Player(user, ctx, symbol)
    assert player.symbol == '@#'


def test_player_init_with_none_symbol():
    user = MagicMock()
    ctx = MagicMock()
    symbol = None
    player = Player(user, ctx, symbol)
    assert player.symbol is None


def test_player_init_with_context_and_user():
    user = MagicMock()
    ctx = MagicMock()
    symbol = 'X'
    player = Player(user, ctx, symbol)
    assert player.user is user
    assert player.ctx is ctx
    assert player.symbol == 'X'


def test_player_init_with_all_parameters():
    user = MagicMock()
    ctx = MagicMock()
    symbol = 'O'
    player = Player(user, ctx, symbol)
    assert player.user is user
    assert player.ctx is ctx
    assert player.symbol == 'O'


def test_player_init_with_custom_user_and_ctx():
    user = MagicMock(spec=discord.User)
    ctx = MagicMock(spec=discord.ext.commands.Context)
    symbol = 'X'
    player = Player(user, ctx, symbol)
    assert player.user is user
    assert player.ctx is ctx
    assert player.symbol == 'X'
