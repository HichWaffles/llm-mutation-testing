import pytest
import random
from bot.exts.fun.tic_tac_toe import AI, check_win
from unittest.mock import AsyncMock, MagicMock

# Mocking Emojis for testing purposes
class Emojis:
    o_square = "O"
    x_square = "X"
    number_emojis = {1: "1️⃣", 2: "2️⃣", 3: "3️⃣", 4: "4️⃣", 5: "5️⃣", 6: "6️⃣", 7: "7️⃣", 8: "8️⃣", 9: "9️⃣"}

# Fix random choice for deterministic testing
random.seed(42)

@pytest.mark.asyncio
async def test_get_move_empty_board():
    board = {i: Emojis.number_emojis[i] for i in range(1, 10)}
