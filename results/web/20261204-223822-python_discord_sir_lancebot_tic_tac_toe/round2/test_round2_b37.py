import pytest
from bot.exts.fun.tic_tac_toe import Game, Player, check_win
from unittest.mock import AsyncMock, MagicMock, patch
import discord





    # Original code would check if any row is all X. Mutation uses None which may raise error or fail to detect.
    # Since this test can't directly verify due to lack of real discord interactions, we assume that mutation makes it not recognize win.






# Due to the complexity of mocking asynchronous interactions and verifying all mutations directly,
# some mutants might be equivalent or hard to detect without real Discord context.
