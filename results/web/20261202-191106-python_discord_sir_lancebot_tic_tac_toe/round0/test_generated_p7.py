import pytest
from unittest.mock import MagicMock
from bot.exts.fun.tic_tac_toe import AI

@pytest.mark.parametrize("user_mention, expected_str", [
    ("Sir Lancebot", "Sir Lancebot"),
    ("User123", "User123"),
    ("", ""),
    ("@user", "@user"),
])
def test_ai_str_returns_user_mention(user_mention, expected_str):
    user = MagicMock(mention=user_mention)
    ai = AI(user, "X")
    result = str(ai)
    assert result == expected_str
