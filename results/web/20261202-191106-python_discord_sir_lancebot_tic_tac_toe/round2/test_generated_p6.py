import pytest
from unittest.mock import MagicMock, patch
from bot.exts.fun.tic_tac_toe import AI, Emojis, check_win

# Mocking the Emojis for testing purposes since they are not defined in the provided module
class MockEmojis:
    o_square = "O"
    x_square = "X"

def setup_module():
    global Emojis
    Emojis = MockEmojis()





