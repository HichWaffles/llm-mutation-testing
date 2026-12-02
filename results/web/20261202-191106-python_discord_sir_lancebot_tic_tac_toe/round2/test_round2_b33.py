import pytest
from unittest.mock import AsyncMock, MagicMock
from bot.exts.fun.tic_tac_toe import is_requester_free, check






# Mutant M128: returns None, so all() is False


@pytest.mark.asyncio
async def test_mutant_m128_game_not_over_author_in_players():
    # Original returns False, mutant returns True
    ctx = MagicMock()
    game = MagicMock()
    game.over = False
    game.players = [MagicMock(user=MagicMock(id=ctx.author.id)), MagicMock(user=MagicMock(id=2))]
