import re
import pytest
from bot.exts.fun.uwu import Uwu
from unittest.mock import MagicMock

def test_emoji_replace_strength_zero():
    mock_match = MagicMock()
    mock_match.group.return_value = "test"
    uwu_instance = Uwu(MagicMock())
    result = uwu_instance._emoji_replace(mock_match, strength=0.0)
    assert result == "test"


def test_emoji_replace_with_null_matchstring():
    mock_match = MagicMock()
    mock_match.group.return_value = None
    uwu_instance = Uwu(MagicMock())
    result = uwu_instance._emoji_replace(mock_match, strength=0.0)
    assert result is None



