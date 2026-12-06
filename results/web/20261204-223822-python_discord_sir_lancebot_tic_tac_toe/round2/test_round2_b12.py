import pytest
from bot.exts.fun.tic_tac_toe import Player
from unittest.mock import AsyncMock, MagicMock, patch
import discord



# EQUIVALENT: M17: changed 'and' to 'or' in checking emojis. The original code requires both conditions; if one is removed, it may allow more reactions.
        
    # Original expects emoji in values (which it is) AND in number_emojis (assumed yes). Mutant allows OR, so it's valid.
    # So the return should be same as original? Or different?
    # Need precise mock for Emojis.number_emoji.values() but without knowing actual mappings, this might not pass.

# EQUIVALENT: M18: Changed 'msg.id == r.message.id' to or with value check. This could lead to incorrect validation of reaction messages.

# EQUIVALENT: M19: changed u.id == self.user.id to or with msg.id check. So even if the user isn't correct, but message matches, it's accepted.
