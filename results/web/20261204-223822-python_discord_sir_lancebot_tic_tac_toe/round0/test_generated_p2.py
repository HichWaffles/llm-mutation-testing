import pytest
from bot.exts.fun.tic_tac_toe import Player
import unittest.mock as mock
import discord
from discord.ext import commands

class TestPlayerInit:
    def test_init_with_user_ctx_and_symbol(self):
        user = mock.MagicMock(spec=discord.User)
        ctx = mock.MagicMock(spec=commands.Context)
        symbol = 'X'
        player = Player(user, ctx, symbol)
        assert player.user is user
        assert player.ctx is ctx
        assert player.symbol == symbol

    def test_init_with_symbol_o(self):
        user = mock.MagicMock(spec=discord.User)
