import pytest
from bot.exts.fun.tic_tac_toe import AI, check_win
from discord import Member, Message
import random
import asyncio
from unittest.mock import MagicMock

# Mocking the Emojis and other dependencies for testing
# Since the actual code uses Emojis, we'll need to mock them for tests
# But for the purpose of this test, we'll assume that the Emojis are properly defined

# Test for mutant M79: returns 6 instead of 5

# Test for mutant M80: open_edges is None

# Test for mutant M81: open_edges includes wrong positions

# Test for mutant M82: open_edges includes 3,4,6,8
