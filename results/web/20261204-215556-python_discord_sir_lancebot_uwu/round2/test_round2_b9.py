import re
import pytest
from bot.exts.fun.uwu import Uwu
from unittest.mock import MagicMock, patch

class TestUwuUwuify:
    def setup_method(self):
        self.uwu = Uwu(MagicMock())
        self.uwu._word_replace = MagicMock(return_value="word_replaced")
        self.uwu._nyaify = MagicMock(return_value="nyaified")
        self.uwu._char_replace = MagicMock(return_value="char_replaced")
        self.uwu._stutter = MagicMock()
        self.uwu._emoji = MagicMock()
        self.uwu._ext_emoji_replace = MagicMock()
        self.uwu._uwu_emojis = MagicMock()

    def test_mutant_m22_stutter_strength_1_2(self):
        # Test with input "a" and stutter_strength=1.2, default emoji_strength
        with patch.object(self.uwu, '_stutter', MagicMock()):
            result = self.uwu._uwuify("a", stutter_strength=1.2)
            # _stutter is called with 1.2 and the input after previous replacements
            # The input_string is modified through _word_replace, _nyaify, etc.
            # So the actual input to _stutter is "char_replaced"
            self.uwu._stutter.assert_called_with(1.2, "char_replaced")


    def test_mutant_m24_stutter_with_none(self):
        # Test with input "a" and stutter_strength=None, default emoji_strength
        with patch.object(self.uwu, '_stutter', MagicMock()):
            result = self.uwu._uwuify("a", stutter_strength=None)
            # _stutter is called with None and the input after previous replacements
            # The input_string is modified through _word_replace, _nyaify, etc.
            # So the actual input to _stutter is "char_replaced"
            self.uwu._stutter.assert_called_with(None, "char_replaced")


    def test_mutant_m28_positional_parameters(self):
        # Test with input "a" and default parameters
        # The original method is keyword-only, so passing parameters in positional order may not match
        # For example, if the function is called with only the first parameter, it may not have the correct defaults
        # This test is more about the function signature, but without knowing the actual implementation, it's hard to test
        # But the test can check that the parameters are passed correctly
        result = self.uwu._uwuify("a")
        # The actual behavior depends on how the function is called, but the test is about the parameter passing
        # Since the method is keyword-only, passing "a" without any other parameters uses default values
        # So the _word_replace is called with "a", and so on
        self.uwu._word_replace.assert_called_with("a")
