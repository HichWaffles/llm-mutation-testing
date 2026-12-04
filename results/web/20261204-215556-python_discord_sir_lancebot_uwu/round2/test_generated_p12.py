import pytest
import re
import random
from unittest.mock import MagicMock, patch, Mock
from bot.exts.fun.uwu import Uwu, Emoji, EMOJIS, REGEX_EMOJI

class TestUwuExtEmojiReplace:
    def test_empty_input(self):
        bot = MagicMock()
        uwu = Uwu(bot)
        result = uwu._ext_emoji_replace("")
        assert result == ""

    def test_single_char_not_match(self):
        bot = MagicMock()
        uwu = Uwu(bot)
        result = uwu._ext_emoji_replace("a")
        assert result == "a"

    def test_single_char_l(self):
        bot = MagicMock()
        uwu = Uwu(bot)
        result = uwu._ext_emoji_replace("l")
        assert result == "l"

    def test_single_char_r(self):
        bot = MagicMock()
        uwu = Uwu(bot)
        result = uwu._ext_emoji_replace("r")
        assert result == "r"

    def test_two_chars_lr(self):
        bot = MagicMock()
        uwu = Uwu(bot)
        result = uwu._ext_emoji_replace("lr")
        assert result == "lr"

    def test_two_chars_rl(self):
        bot = MagicMock()
        uwu = Uwu(bot)
        result = uwu._ext_emoji_replace("rl")
        assert result == "rl"

    def test_two_chars_ll(self):
        bot = MagicMock()
        uwu = Uwu(bot)
        result = uwu._ext_emoji_replace("ll")
        assert result == "ll"

    def test_input_with_whitespace_and_letter(self):
        bot = MagicMock()
        uwu = Uwu(bot)
        result = uwu._ext_emoji_replace(" a ")
        assert result == " a "

    def test_input_with_multiple_whitespace_and_letters(self):
        bot = MagicMock()
        uwu = Uwu(bot)
        result = uwu._ext_emoji_replace(" a b c ")
        assert result == " a b c "

    def test_emoji_replace_with_non_displayable_emoji(self):
        # Test with an emoji ID that is too short (e.g., 3 digits) and not displayable
        bot = MagicMock()
        bot.get_emoji = MagicMock(return_value=None)
        uwu = Uwu(bot)
        # Original regex may not match because of the ID length, so no replacement happens
        # The expected value should be same as input since it's not replaced.
        with patch('random.choice', return_value="UwU"):
            result = uwu._ext_emoji_replace("<:test:123>")
        # Since REGEX_EMOJI does not match this due to ID length, no replacements are done
        assert result == "<:test:123>"

    def test_emoji_replace_with_displayable_emoji(self):
        bot = MagicMock()
        bot.get_emoji = MagicMock(return_value=Mock(name="test", uid=123, animated=False))
        uwu = Uwu(bot)
        result = uwu._ext_emoji_replace("<:test:123>")
        assert result == "<:test:123>"

    
    def test_emoji_replace_with_animated_emoji_displayable(self):
        bot = MagicMock()
        bot.get_emoji = MagicMock(return_value=Mock(name="test", uid=123, animated=True))
        uwu = Uwu(bot)
        result = uwu._ext_emoji_replace("<a:test:123>")
        assert result == "<a:test:123>"

    def test_emoji_with_valid_id_that_can_be_replaced(self):
        bot = MagicMock()
        bot.get_emoji = MagicMock(return_value=None)  # Not displayable
        uwu = Uwu(bot)
        with patch('random.choice', return_value="OwO"):
            input_str = f"<:example:{'1'*15}>"
            result = uwu._ext_emoji_replace(input_str)
            # Assuming that the id has enough length to be matched by REGEX_EMOJI
            # The code should replace this emoji with OwO
            assert "OwO" in result

    def test_emoji_with_long_id_that_is_not_displayable(self):
        bot = MagicMock()
        bot.get_emoji = MagicMock(return_value=None)
        uwu = Uwu(bot)
        with patch('random.choice', return_value="UwU"):
            long_id = '1' * 20  # 20 digits which is within regex pattern (>=15 and <=21?)
            input_str = f"<:test:{long_id}>"
            result = uwu._ext_emoji_replace(input_str)
            # If the regex matches, it will be replaced.
            assert "UwU" in result
