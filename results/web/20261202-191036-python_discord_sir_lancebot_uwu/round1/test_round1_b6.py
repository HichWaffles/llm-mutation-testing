import pytest
import re
from functools import partial
from unittest.mock import MagicMock

class Uwu:
    def __init__(self, bot: MagicMock):
        self.bot = bot

    def _stutter_replace(self, strength: float, match: re.Match) -> str:
        # Placeholder for the actual replacement logic
        return match.group(0)  # This is a dummy implementation for testing

    def _stutter(self, strength: float, input_string: str) -> str:
        """Adds stuttering to a string."""
        return REGEX_STUTTER.sub(partial(self._stutter_replace, strength=strength), input_string, 0)

# Mock the regex and partial function for testing
REGEX_STUTTER = re.compile(r"(\s)([a-zA-Z])")


