import pytest
from bot.exts.fun.tic_tac_toe import Player
from unittest.mock import AsyncMock, MagicMock, patch
import discord
import asyncio

# Mocking the Emojis and Context for testing
class Emojis:
    number_emojis = {
        "1️⃣": 1,
        "2️⃣": 2,
        "3️⃣": 3,
        "4️⃣": 4,
        "5️⃣": 5,
        "6️⃣": 6,
        "7️⃣": 7,
        "8️⃣": 8,
        "9️⃣": 9
    }

class Context:
    def __init__(self):
        self.bot = MagicMock()
        self.message = MagicMock(id=123)
        self.user = MagicMock(id=456)
        self.channel = MagicMock()

