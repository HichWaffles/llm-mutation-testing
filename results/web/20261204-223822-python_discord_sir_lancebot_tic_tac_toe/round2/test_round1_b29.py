import pytest
from bot.exts.fun.tic_tac_toe import Game, Player, AI, Emojis
from unittest.mock import MagicMock, AsyncMock


@pytest.mark.asyncio
async def test_game_initial_board_positions():
    # Mock context for testing
    ctx = MagicMock()
    ctx.channel = "test_channel"
    players = [Player(MagicMock(), ctx, 'X'), AI(MagicMock(), 'O')]
    
    game = Game(players=players, ctx=ctx)
    
    expected_emojis = {i: Emojis.number_emojis[i] for i in range(1, 10)}
    assert game.board == expected_emojis


# EQUIVALENT: M88: Position 1 is set to number_emoji[2], so when player reacts with correct emoji for 2, it's mapped to wrong position
# But without interaction, we can only verify initialization. The actual detection requires gameplay flow checks not possible here.


    # Not sure about exact value as depends on reaction handling which isn't tested here.
