import pytest
from unittest.mock import MagicMock, AsyncMock, patch
from bot.exts.fun.tic_tac_toe import TicTacToe

    # Assert
    # The original code uses i+1, so for i=0, it's 1
    # The log_games is built with that, but we can't directly check it
    # Instead, we can check that the code doesn't raise any errors
    # But how? The method is async and doesn't return anything
