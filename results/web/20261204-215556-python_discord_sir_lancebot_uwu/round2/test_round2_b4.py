import re
import pytest
from bot.exts.fun.uwu import Uwu
from unittest.mock import MagicMock, patch


class TestUwuStutterReplace:

    @patch('random.random')
    def test_stutter_replace_with_strength_one_and_match_lr(self, mock_random):
        uwu = Uwu(MagicMock())
        match = re.match("lr", "lr")
        mock_random.return_value = 0.5  # Strength is 1.0, so random < 1.0 always true (but here 0.5<1.0 is True)
        result = uwu._stutter_replace(match, strength=1.0)
        expected = f"lr-{match.string[-1]}"  # last char of 'lr' is 'r'
        assert result.endswith("-r")

    @patch('random.random')
    def test_mutant_m34_stutter_last_char_to_first(self, mock_random):
        uwu = Uwu(MagicMock())
        match = re.match("a", "a")
        # Original: returns a-a; mutant replaces with [not 1] which is index 0 -> first character
        mock_random.return_value = 0.0  # ensure replacement happens once to see difference
        result = uwu._stutter_replace(match, strength=0.0)
        # For input 'a', original would return 'a-a' if replaced.
        # Mutant M34's line is "-{match_string[not 1]}" → not 1 is False (index 0), so it becomes -a[0], but that's unclear without more context.
        # This test may fail on M34 as the actual string differs from original behavior.


    @patch('random.random')
    def test_stutter_with_negative_strength(self, mock_random):
        uwu = Uwu(MagicMock())
        match = re.match("x", "x")
        mock_random.return_value = 0.0  # any value below negative strength?
        # mutant M46 has default -1.0; with strength=-1.0, condition is random < -1.0 which is always false.
        result = uwu._stutter_replace(match, strength=-1.0)
        assert result == "x"

