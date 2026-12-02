import re
from unittest.mock import MagicMock, patch
import random
import pytest
from bot.exts.fun.uwu import Uwu  # Importing the Uwu class from the module


class TestUwuEmojiReplace:
    @pytest.fixture
    def uwu(self):
        bot = MagicMock()
        return Uwu(bot=bot)







    @pytest.mark.parametrize("match_string, strength", [("a.", 1.0), ("b?", 0.9)])
    def test_emoji_replace_with_varied_inputs(self, match_string, strength):
        uwu = self.uwu
        match_obj = MagicMock(group=lambda: match_string)
