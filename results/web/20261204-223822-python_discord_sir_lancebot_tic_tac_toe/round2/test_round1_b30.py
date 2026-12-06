import pytest
from bot.exts.fun.tic_tac_toe import check_win, Game, Player, AI
from unittest.mock import AsyncMock, MagicMock, patch
import discord
import random
import asyncio

# Mocking necessary classes and constants
Emojis = {
    'number_emojis': {1: ' one', 2: ' two', 3: ' three',
                      4: ' four', 5: ' five', 6: ' six',
                      7: ' seven', 8: ' eight', 9: ' nine'}
}


# Mutant M501 changes position 2 to index 1. Let's see if that affects move detection.

    # If the correct selection was made based on wrong mapping, maybe it's invalid. But without real testing conditions, hard to verify

# Mutant M503 changes position 3 to index 2. Let's see if that affects AI decisions.

# Equivalence comments: Some mutants may not affect observable behavior since the initial board setup isn't directly used by other functions except during reactions and moves which are tested indirectly through get_move() methods. The exact impact depends on how those methods use the emoji values against the position mappings, but without actual interaction with Discord's reaction system, it's hard to test precisely.
