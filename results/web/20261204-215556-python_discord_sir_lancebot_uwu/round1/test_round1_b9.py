import re
import pytest
from bot.exts.fun.uwu import Uwu, EMOJIS
from unittest.mock import MagicMock, patch

def test_emoji_replace_strength_1_0():
    uwu = Uwu(MagicMock())
    match = re.match(r'l', 'l')
    with patch('random.random', return_value=0.0):  # Ensure replacement happens
        result = uwu._emoji_replace(match, strength=1.0)
    assert result.startswith(' ')
    assert result.endswith(' ')
    assert any(emoji in result for emoji in EMOJIS)

def test_emoji_replace_strength_neg1_0():
    uwu = Uwu(MagicMock())
    match = re.match(r'l', 'l')
    with patch('random.random', return_value=0.5):  # Ensure no replacement
        result = uwu._emoji_replace(match, strength=-1.0)
    assert result == 'l'

def test_emoji_replace_strength_0_0():
    uwu = Uwu(MagicMock())
    match = re.match(r'l', 'l')
    with patch('random.random', return_value=0.0):  # Ensure replacement happens
        result = uwu._emoji_replace(match, strength=0.0)
    assert result == 'l'
    with patch('random.random', return_value=0.5):  # Ensure no replacement
        result = uwu._emoji_replace(match, strength=0.0)
    assert result == 'l'

def test_emoji_replace_strength_1_0_with_multiple_chars():
    uwu = Uwu(MagicMock())
    match = re.match(r'lr', 'lr')
    with patch('random.random', return_value=0.0):
        result = uwu._emoji_replace(match, strength=1.0)
    assert result.startswith(' ')
    assert result.endswith(' ')
    assert any(emoji in result for emoji in EMOJIS)
