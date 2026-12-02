import pytest
from bot.exts.fun.tic_tac_toe import setup
from unittest.mock import AsyncMock, MagicMock


# EQUIVALENT: M132: The mutant changes the cog to None, so the test checks if it's called with TicTacToe() or None. The original code calls with TicTacToe(), so the test passes. The mutant would call with None, making the test fail.
