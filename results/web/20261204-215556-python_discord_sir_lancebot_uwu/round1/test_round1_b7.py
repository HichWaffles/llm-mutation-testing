import re
import pytest
from bot.exts.fun.uwu import Uwu
from unittest.mock import MagicMock, patch

class TestUwuEmoji:
    @pytest.fixture
    def uwu_instance(self):
        return Uwu(MagicMock())






    def test_emoji_with_count_one_and_no_matches(self, uwu_instance):
        # The code does not use count=1, so no replacement is done
        with patch('bot.exts.fun.uwu.Uwu._emoji_replace') as mock_replace:
            mock_replace.return_value = ":-)"
            result = uwu_instance._emoji(strength=1, input_string="abc")
            # No matches, so no replacement
            assert result == "abc"

