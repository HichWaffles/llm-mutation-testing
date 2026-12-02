import re
from unittest.mock import MagicMock, patch, Mock
import pytest
from bot.exts.fun.uwu import Uwu


def test_stutter_with_strength_0_and_input_a():
    uwu = Uwu(bot=MagicMock())
    match = Mock(spec=re.Match)
    match.group.return_value = "a"
    result = uwu._stutter_replace(match, strength=0.0)
    assert result == "a"
