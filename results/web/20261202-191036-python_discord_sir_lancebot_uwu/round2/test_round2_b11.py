import pytest
from unittest.mock import MagicMock, Mock

class Uwu:
    def __init__(self, bot: MagicMock):
        self.bot = bot
    
    def _emoji_replace(self, match: MagicMock, strength: float = 0.0) -> str:
        """Replaces a punctuation character with an emoticon."""
        match_string = match.group()
        if random.random() < strength:
            return f" {random.choice(EMOJIS)} "
        return match_string







# The following tests are based on mutants changing default strengths.
# Mutant M88: default is 1.0 -> any call without parameter will use 1.0 leading to replacements every time.
# Mutant M89: default is -1.0 -> calls without parameters never replace.
