import pytest
from bot.exts.fun.tic_tac_toe import Game, check_win, Player
from unittest.mock import AsyncMock, MagicMock, patch
import discord
from discord import Message, Embed, Reaction

# Mock Context and other objects
class MockContext:
    def __init__(self):
        self.bot = MagicMock()
        self.send = AsyncMock()
        self.message = MagicMock(id=123)
        self.reactions = []
        self.channel = MagicMock()  # Added channel attribute

    def add_reaction(self, emoji):
        self.reactions.append(emoji)

    def remove_reaction(self, emoji):
        if emoji in self.reactions:
            self.reactions.remove(emoji)

# Mock Emojis
class Emojis:
    number_emojis = {1: "1️⃣", 2: "2️⃣", 3: "3️⃣", 4: "4️⃣", 5: "5️⃣", 6: "6️⃣", 7: "7️⃣", 8: "8️⃣", 9: "9️⃣"}

# Mock Player and AI
class MockPlayer(Player):
    def __init__(self, user, ctx, symbol):
        super().__init__(user, ctx, symbol)
        self.user = MagicMock(id=1)
        self.ctx = MockContext()
        self.symbol = "X"

    async def get_move(self, board, msg):
        return False, 1  # Mock return value

class MockAI(Player):
    def __init__(self, user, ctx, symbol):
        super().__init__(user, ctx, symbol)
        self.user = MagicMock(id=2)
        self.ctx = MockContext()
        self.symbol = "O"

# Test for draw message

# Test for win detection

# Test for timeout during player's turn

# Test for draw with no winner

# Test for check_win with all X
@pytest.mark.asyncio
async def test_check_win_all_x():
    board = {1: "X", 2: "X", 3: "X", 4: "X", 5: "X", 6: "X", 7: "X", 8: "X", 9: "X"}
    result = check_win(board)
    assert result is True

# Test for check_win with horizontal X row 1-3
@pytest.mark.asyncio
async def test_check_win_horizontal_x_row_1_2_3():
    board = {1: "X", 2: "X", 3: "X", 4: "O", 5: "O", 6: "O", 7: "O", 8: "O", 9: "O"}
    result = check_win(board)
    assert result is True

# Test for check_win with horizontal X row 4-6
@pytest.mark.asyncio
async def test_check_win_horizontal_x_row_4_5_6():
    board = {1: "O", 2: "O", 3: "O", 4: "X", 5: "X", 6: "X", 7: "O", 8: "O", 9: "O"}
    result = check_win(board)
    assert result is True

# Test for check_win with horizontal X row 7-9
@pytest.mark.asyncio
async def test_check_win_horizontal_x_row_7_8_9():
    board = {1: "O", 2: "O", 3: "O", 4: "O", 5: "O", 6: "O", 7: "X", 8: "X", 9: "X"}
    result = check_win(board)
    assert result is True
