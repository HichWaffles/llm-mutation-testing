import pytest
import re
from unittest.mock import MagicMock
from functools import partial

class Uwu:
    def __init__(self, bot: MagicMock):
        self.bot = bot

    def _emoji_replace(self, match, strength: float):
        # Placeholder for actual replacement logic
        # This is a mock implementation for testing purposes
        # Actual logic would depend on the match and strength
        return "😊" if match.group() == "!" else "🙂"

    def _emoji(self, strength: float, input_string: str) -> str:
        """Replaces some punctuation with emoticons."""
        return re.compile(r"[.!?\r\n\t]").sub(partial(self._emoji_replace, strength=strength), input_string, 0)

REGEX_PUNCTUATION = re.compile(r"[.!?\r\n\t]")



