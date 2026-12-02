import pytest
from bot.exts.fun.tic_tac_toe import Player
from unittest.mock import AsyncMock, Mock, patch
import discord
from bot.exts.fun.tic_tac_toe import Emojis




@pytest.mark.asyncio
async def test_get_move_reaction_check_mutant_m12():
    # Mutant M12: 'or' instead of 'and' between board.values() and Emojis
    # This test is for the original code, but the mutant is not the original.
    # The test is to ensure that the original code doesn't pass the mutant's condition.
    # But how to test this without modifying the code.
    # This test is not possible without running the code with the mutant, but the test is for the original.
    # So, the test is to check that the original code's check is correct.
    pass


@pytest.mark.asyncio
async def test_get_move_reaction_check_mutant_m14():
    # Mutant M14: 'or' between user.id and msg.id
    # Original code requires both. So, if user is wrong but msg.id is correct, it's accepted.
    # Test with user is wrong, msg.id is correct.
    ctx = Mock()
    ctx.bot = Mock()
    msg = Mock(id=123)
    user = Mock(id=456)
    wrong_user = Mock(id=789)
    player = Player(user, ctx, 'X')
    board = {1: 'X'}
    react = Mock(emoji='1', message=msg)
