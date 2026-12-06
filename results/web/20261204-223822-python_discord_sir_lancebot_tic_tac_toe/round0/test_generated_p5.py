import pytest
import discord
from unittest.mock import MagicMock
from bot.exts.fun.tic_tac_toe import AI

@pytest.mark.asyncio
async def test_init_sets_user_and_symbol():
    # Test with 'X' symbol
    member = MagicMock(spec=discord.Member)
    ai = AI(member, 'X')
    assert ai.user == member
    assert ai.symbol == 'X'

    # Test with 'O' symbol
    member2 = MagicMock(spec=discord.Member)
    ai2 = AI(member2, 'O')
    assert ai2.user == member2
    assert ai2.symbol == 'O'

    # Test with different members and symbols
    member3 = MagicMock(spec=discord.Member)
    symbol3 = 'Y'
    ai3 = AI(member3, symbol3)
    assert ai3.user == member3
    assert ai3.symbol == symbol3

    # Test with None symbol (though not expected, but the code doesn't validate it)
    member4 = MagicMock(spec=discord.Member)
    ai4 = AI(member4, None)
    assert ai4.user == member4
    assert ai4.symbol is None
