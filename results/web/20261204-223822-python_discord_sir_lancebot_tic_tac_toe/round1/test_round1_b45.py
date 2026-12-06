import pytest
from bot.exts.fun.tic_tac_toe import Game, check_win, Player
from unittest.mock import AsyncMock, MagicMock, patch
import discord



    # Original code calls add_reactions(board)
    # The test is about whether add_reactions is called with the correct board
    # Since board is a message object, the test can't verify its content, but the method is called

    # The loop runs 9 times, but the actual behavior depends on the board and players
    # The test can't verify the exact steps, but the loop is executed 9 times





    # The board is edited with the new format
    # The test can't verify the exact embed, but the code is supposed to call board.edit()

    # The code calls board.clear_reaction with the emoji
    # The test can't verify the exact emoji, but the method is called

