import pytest
from bot.exts.fun.tic_tac_toe import AI, check_win
import discord
import random
import asyncio
import unittest

# Mocking Emojis for the test (assuming Emojis is a module with number_emojis)
# Since the actual code uses Emojis, we need to mock it for the test
class MockEmojis:
    number_emojis = {
        1: "1",
        2: "2",
        3: "3",
        4: "4",
        5: "5",
        6: "6",
        7: "7",
        8: "8",
        9: "9",
    }

# Patch Emojis in the test
import sys
from bot.exts.fun.tic_tac_toe import Emojis
sys.modules['bot.exts.fun.tic_tac_toe.Emojis'] = MockEmojis

# Now, the test can proceed with the correct Emojis






