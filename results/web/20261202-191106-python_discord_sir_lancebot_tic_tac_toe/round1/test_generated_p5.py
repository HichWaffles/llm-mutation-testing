import pytest
import discord
from unittest.mock import MagicMock
from bot.exts.fun.tic_tac_toe import AI

@pytest.mark.asyncio
async def test_ai_init_with_user_and_symbol():
    member = MagicMock(spec=discord.Member)
    symbol = "X"
    ai = AI(member, symbol)
    assert ai.user == member
    assert ai.symbol == symbol

@pytest.mark.asyncio
async def test_ai_init_with_empty_symbol():
    member = MagicMock(spec=discord.Member)
    symbol = ""
    ai = AI(member, symbol)
    assert ai.user == member
    assert ai.symbol == ""

@pytest.mark.asyncio
async def test_ai_init_with_number_symbol():
    member = MagicMock(spec=discord.Member)
    symbol = "3"
    ai = AI(member, symbol)
    assert ai.user == member
    assert ai.symbol == "3"

@pytest.mark.asyncio
async def test_ai_init_with_special_characters():
    member = MagicMock(spec=discord.Member)
    symbol = "!"
    ai = AI(member, symbol)
    assert ai.user == member
    assert ai.symbol == "!"

@pytest.mark.asyncio
async def test_ai_init_with_none_symbol():
    member = MagicMock(spec=discord.Member)
    symbol = None
    ai = AI(member, symbol)
    assert ai.user == member
    assert ai.symbol is None

@pytest.mark.asyncio
async def test_ai_init_with_context_and_user():
    member = MagicMock(spec=discord.Member)
    symbol = "O"
    ai = AI(member, symbol)
    assert ai.user == member
    assert ai.symbol == "O"

@pytest.mark.asyncio
async def test_ai_init_with_custom_user_and_ctx():
    member = MagicMock(spec=discord.Member)
    symbol = "X"
    ai = AI(member, symbol)
    assert ai.user == member
    assert ai.symbol == "X"
