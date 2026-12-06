import pytest
from unittest.mock import MagicMock, AsyncMock
from bot.exts.fun.tic_tac_toe import Player, Emojis



@pytest.mark.asyncio
async def test_get_move_reaction_with_valid_emoji():
    user = MagicMock(id=123)
    ctx = MagicMock(bot=MagicMock(), wait_for=AsyncMock(return_value=(MagicMock(message=MagicMock(id=123)), None)))
    symbol = 'X'
    player = Player(user=user, ctx=ctx, symbol=symbol)
    board = {'0': 'X', '1': 'O', '2': 'O'}
    msg = MagicMock(id=123)
