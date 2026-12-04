import re
import pytest
from bot.exts.fun.uwu import Uwu, Emoji
from unittest.mock import MagicMock, patch
import random
import sys

# Mocking Bot class for testing
class MockBot:
    def get_emoji(self, uid):
        # For testing purposes, return some mock values
        pass

def create_uwu(bot=None):
    """Helper to create Uwu instance."""
    if bot is None:
        bot = MockBot()
    return Uwu(bot=bot)

@pytest.fixture
def uwu_instance():
    bot = MockBot()
    return create_uwu(bot)


@patch('random.choice')
def test_mutant_m25_includes_more_emojis_for_replacement(mock_random_choice):
    # Mutant M25 changes condition to e or not can_display
    # Let's say there are two emojis:
    # - one that is valid (e is True) and cannot display (can_display returns false)
    # - another invalid emoji where e is false and can_display returns true?
    # This may change the selection of replacements.

    bot = MockBot()
    bot.get_emoji = MagicMock(return_value=None)  # so any emoji can't be displayed
    
    def create_mock_emoji(name: str, uid: int, animated: bool=False):
        return Emoji(name=name, uid=uid, animated=animated)

    input_string = "<a>:test:123>"
    
    # Original regex will match "test" as name, but let's assume the actual matches are processed properly.
    uwu = Uwu(bot=bot)
    original_result = uwu._ext_emoji_replace(input_string)
    
    # With mutant M25, it includes more Emojis. But how does it affect replacement?
    # It depends on what 'e' represents here. The code has {Emoji.from_match(match)...}
    # So if an Emoji object is created with a valid name/UID, then e is non-None? Maybe in this case,
    # since get_emoji always returns None, e.can_display() is False. So for each e, condition becomes e or not False => True
    # Hence all emojis would be considered for replacement, leading to possible incorrect substitutions.
    # Test that when such mutation exists, the function replaces even though displayable is false.

@patch('random.choice')
def test_mutant_m26_incorrect_regex_pattern(mock_random_choice):
    bot = MockBot()
    bot.get_emoji = MagicMock(return_value=None)  # so can't display
    
    def create_mock_emoji(name: str, uid: int, animated: bool=False):
        return Emoji(name=name, uid=uid, animated=animated)

    input_str = "<a>:test:123>"
    uwu = Uwu(bot=bot)
    
    # Original regex joins keys with | and compiles correctly. Mutant uses XX|XX.join which may break pattern matching.
    original_result = uwu._ext_emoji_replace(input_str)
    
    # With mutant M26, the compiled regex is wrong, so substitution doesn't happen properly.
