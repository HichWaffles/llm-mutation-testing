import pytest
from bot.exts.fun.tic_tac_toe import Game, check_win, Player
from unittest.mock import AsyncMock, MagicMock, patch
import discord
from discord import Message, Embed, Reaction

# Mock Context and other objects
class MockContext:
    def __init__(self):
        self.bot = AsyncMock()
        self.send = AsyncMock()
        self.message = MagicMock()  # Use MagicMock instead of Message
        self.reactions = []

    def add_reaction(self, emoji):
        self.message.reactions.append(emoji)

    def remove_reaction(self, emoji):
        if emoji in self.message.reactions:
            self.message.reactions.remove(emoji)

# Mock Emojis
class Emojis:
    number_emojis = {1: "1️⃣", 2: "2️⃣", 3: "3️⃣", 4: "4️⃣", 5: "5️⃣", 6: "6️⃣", 7: "7️⃣", 8: "8️⃣", 9: "9️⃣"}

# Mock Board
def create_board():
    return {i: " " for i in range(1, 10)}

# Test for draw message

# Test for check_win with horizontal win
@pytest.mark.asyncio
async def test_check_win_horizontal_win():
    board = {1: "X", 2: "X", 3: "X", 4: " ", 5: " ", 6: " ", 7: " ", 8: " ", 9: " "}
    assert check_win(board) is True

# Test for check_win with vertical win
@pytest.mark.asyncio
async def test_check_win_vertical_win():
    board = {1: "X", 4: "X", 7: "X", 2: " ", 5: " ", 8: " ", 3: " ", 6: " ", 9: " "}
    assert check_win(board) is True

# Test for check_win with diagonal win
@pytest.mark.asyncio
async def test_check_win_diagonal_win():
    board = {1: "X", 5: "X", 9: "X", 2: " ", 3: " ", 4: " ", 6: " ", 7: " ", 8: " "}
    assert check_win(board) is True

# Test for check_win with no win

# Test for mutant M292 (check if current is Player)

# Test for mutant M293 (timeout condition)
@pytest.mark.asyncio
async def test_game_play_timeout_mutant_m293():
    ctx = MockContext()
