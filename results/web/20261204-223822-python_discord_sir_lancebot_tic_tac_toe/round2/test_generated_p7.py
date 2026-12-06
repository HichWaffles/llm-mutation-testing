from bot.exts.fun.tic_tac_toe import AI
from unittest.mock import MagicMock

def test_ai_str_returns_user_mention():
    mock_user = MagicMock()
    mock_user.mention = "@Sir Lancebot"
    ai = AI(bot_user=mock_user, symbol="X")
    result = ai.__str__()
    assert result == "@Sir Lancebot"

def test_ai_str_with_different_mention():
    mock_user = MagicMock()
    mock_user.mention = "Hello"
    ai = AI(bot_user=mock_user, symbol="O")
    result = ai.__str__()
    assert result == "Hello"

def test_ai_str_with_empty_mention():
    mock_user = MagicMock()
    mock_user.mention = ""
    ai = AI(bot_user=mock_user, symbol="X")
    result = ai.__str__()
    assert result == ""

def test_ai_str_with_custom_user_mention():
    mock_user = MagicMock()
    mock_user.mention = "TestUser"
    ai = AI(bot_user=mock_user, symbol="Y")
    result = ai.__str__()
    assert result == "TestUser"
