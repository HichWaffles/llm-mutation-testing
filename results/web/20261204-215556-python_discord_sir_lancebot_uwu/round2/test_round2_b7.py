import re
import pytest
from bot.exts.fun.uwu import Uwu
from unittest.mock import MagicMock, patch


class TestUwuEmojiReplace:


        # Since the exact emoji depends on random.choice, but in this patch it's controlled by mocks?


    @pytest.mark.parametrize(
        "strength", [0.0, 1.0, -1.0],
        ids=["zero", "one", "negative"]
    )
    def test_default_strenght_behavior(self, strength):
        uwu = Uwu(bot=MagicMock())
        match_mock = MagicMock(group=lambda: '')
        result = uwu._emoji_replace(match=match_mock, strength=strength)
        if strength >= 0:
            # For positive strengths, replacement may happen
            pass
        elif strength < 0:
            # Negative strength should not replace anything
            assert result == ''
