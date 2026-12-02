import pytest
from unittest.mock import MagicMock
import re
import random


class Uwu(MagicMock):
    def __init__(self, bot: MagicMock):
        super().__init__()
        self.bot = bot

    def _stutter_replace(self, match: re.Match, strength: float = 0.0) -> str:
        """Replaces a single character with a stuttered character."""
        match_string = match.group()
        if random.random() < strength:
            return f"{match_string}-{match_string[-1]}"  # Stutter the last character
        return match_string


@pytest.fixture
def uwu(bot_mock):
    return Uwu(bot_mock)










    # since it's based on randomness, but with strength=1, the code will modify every time.
    # to make this deterministic, we can set a seed here (but that would be outside of normal usage).
    # however, for testing purposes, let's assume that due to randomness, it might vary, so better to check against possible correct format.


# Test where mutant M23 changes index -1 to +1:
