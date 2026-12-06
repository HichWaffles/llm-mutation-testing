import pytest
from bot.exts.fun.tic_tac_toe import AI, check_win
from discord import Member
import random
import asyncio
from unittest.mock import Mock

# Mocking the AI class with symbol 'X' and 'O' to test different scenarios

# Mutant M440: for symbol in [] (no symbols)
# The code skips checking any symbol, so it can't find a winning move
# So the original code would find it, but mutant would not

# Mutant M441: for move in []
# The code skips checking any move, so it can't find a winning move
# So the original code would find it, but mutant would not

# Test when board is empty and AI's symbol is X
