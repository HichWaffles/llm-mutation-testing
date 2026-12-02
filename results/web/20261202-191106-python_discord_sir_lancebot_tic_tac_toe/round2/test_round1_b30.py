import pytest
from bot.exts.fun.tic_tac_toe import Game
from unittest.mock import AsyncMock, patch

@pytest.mark.asyncio
async def test_add_reactions_calls_add_reaction_with_correct_emoji():
    msg = AsyncMock()
    # Patch Emojis.number_emojis to have known values for testing
    with patch('bot.exts.fun.tic_tac_toe.Emojis.number_emojis', new={1: '1', 2: '2', 3: '3'}):
        await Game.add_reactions(msg)
    # Check that msg.add_reaction was called with each of the values
    # The original code loops through the values, so each value is passed
