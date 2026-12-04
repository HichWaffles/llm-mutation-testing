import pytest
from unittest.mock import MagicMock
from bot.exts.fun.uwu import Uwu


@pytest.mark.asyncio
async def test_empty_input():
    mock_bot = MagicMock()
    uwu = Uwu(mock_bot)
    result = uwu._char_replace("")
    assert result == ""


@pytest.mark.asyncio
async def test_single_char_not_match():
    mock_bot = MagicMock()
    uwu = Uwu(mock_bot)
    # Test 'a' which doesn't match any pattern
    result = uwu._char_replace("a")
    assert result == "a"


@pytest.mark.asyncio
async def test_single_char_l():
    mock_bot = MagicMock()
    uwu = Uwu(mock_bot)
    # 'l' should be replaced by 'w'
    result = uwu._char_replace("l")
    assert result == "w"


@pytest.mark.asyncio
async def test_single_char_r():
    mock_bot = MagicMock()
    uwu = Uwu(mock_bot)
    # 'r' should be replaced by 'w'
    result = uwu._char_replace("r")
    assert result == "w"


@pytest.mark.asyncio
async def test_two_chars_lr():
    mock_bot = MagicMock()
    uwu = Uwu(mock_bot)
    # 'lr' - both l and r. Let's assume they are matched and replaced with w.
    expected_result = "ww"
    result = uwu._char_replace("lr")
    assert result == expected_result


@pytest.mark.asyncio
async def test_two_chars_rl():
    mock_bot = MagicMock()
    uwu = Uwu(mock_bot)
    # 'rl' - first is r, then l. Both may be replaced if conditions met.
    expected_result = "ww"
    result = uwu._char_replace("rl")
    assert result == expected_result


@pytest.mark.asyncio
async def test_two_chars_ll():
    mock_bot = MagicMock()
    uwu = Uwu(mock_bot)
    # two l's in a row. Each might match as per regex?
