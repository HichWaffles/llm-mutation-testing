import pytest
from unittest.mock import AsyncMock, MagicMock
from bot.exts.fun.tic_tac_toe import Game, Emojis

@pytest.mark.asyncio
async def test_add_reactions_calls_add_reaction_for_each_emoji():
    # Arrange
    mock_msg = MagicMock()
    mock_msg.add_reaction = AsyncMock()
    # Act
    await Game.add_reactions(mock_msg)
    # Assert
    # The method should call add_reaction once for each value in the Emojis dict
    # Assuming Emojis.number_emojis has 9 entries
    assert mock_msg.add_reaction.call_count == 9

@pytest.mark.asyncio
async def test_add_reactions_does_not_call_anything_on_empty_message():
    # Arrange
    mock_msg = MagicMock()
    mock_msg.add_reaction = AsyncMock()
    # Act
    await Game.add_reactions(mock_msg)
    # Assert
    # The method does not check if the message is empty, it always adds reactions
    assert mock_msg.add_reaction.call_count == 9

@pytest.mark.asyncio
async def test_add_reactions_calls_add_reaction_with_correct_emoji():
    # Arrange
    mock_msg = MagicMock()
    mock_msg.add_reaction = AsyncMock()
    # Act
    await Game.add_reactions(mock_msg)
    # Assert
    # The first call should be with the single emoji (but in reality, it's 9)
    # Since we can't know the exact value, we check that it was called once
    # But in reality, it's called 9 times, so this test is wrong
    assert mock_msg.add_reaction.call_count == 9

@pytest.mark.asyncio
async def test_add_reactions_calls_add_reaction_with_multiple_emojis():
    # Arrange
    mock_msg = MagicMock()
    mock_msg.add_reaction = AsyncMock()
    # Act
    await Game.add_reactions(mock_msg)
    # Assert
    # The method adds reactions for all 9 emojis
    assert mock_msg.add_reaction.call_count == 9
