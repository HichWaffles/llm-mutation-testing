import pytest
from unittest.mock import AsyncMock, Mock, patch
from bot.exts.fun.tic_tac_toe import TicTacToe, check_win, is_channel_free, is_requester_free
from discord import User, Member, Message, Emoji
import asyncio




    # The code proceeds to create a game, so the test passes without checking the game creation.


    # Check if game is created with AI
    # Since the Game is not fully mocked, we can't verify it, but the code path is taken.



    # The code proceeds to create game and get confirmation
    # The test is more about the code path, not the actual game logic.
