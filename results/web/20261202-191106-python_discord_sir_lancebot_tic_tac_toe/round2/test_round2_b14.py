import pytest
from bot.exts.fun.tic_tac_toe import AI, check_win
from discord import Member, Message
import random
import copy
from unittest.mock import Mock

# Mocking the Emojis and other dependencies for testing
# Since the actual Emojis are not provided, we'll assume they are defined in the module
# For the purpose of testing, we'll define them as placeholders
Emojis = type('Emojis', (object,), {
    'o_square': 'o',
    'x_square': 'x',
    'number_emojis': {1: '1', 2: '2', 3: '3', 4: '4', 5: '5', 6: '6', 7: '7', 8: '8', 9: '9'}
})

    # The exact move depends on the random choice, but the code should return a valid move

    # The exact move depends on the random choice, but the code should return a valid move

    # The exact move is not clear, but the code should return a valid move

    # The exact move depends on the random choice, but the code should return a valid move
