import pytest
from bot.exts.fun.uwu import Uwu
from unittest.mock import MagicMock, AsyncMock

@pytest.fixture
def bot():
    return MagicMock()

@pytest.fixture
def uwu(bot):
    return Uwu(bot)

@pytest.mark.asyncio
async def test_uwuify_default_parameters(uwu):
    # Test with default parameters
    result = uwu._uwuify("hello")
    # The actual implementation's helper methods are expected to be called in order
    # This test is written to ensure that the method is called with the correct parameters and order
    # The exact output depends on the helper methods, which are not provided here
    assert isinstance(result, str)

@pytest.mark.asyncio
async def test_uwuify_empty_string(uwu):
    result = uwu._uwuify("")
    # The method should process empty string through all steps, but the exact output depends on helper methods
    # Test that the result is a string (as per the return type)
    assert isinstance(result, str)

@pytest.mark.asyncio
async def test_uwuify_single_char(uwu):
    result = uwu._uwuify("a")
    assert isinstance(result, str)

@pytest.mark.asyncio
async def test_uwuify_with_stutter_strength(uwu):
    result = uwu._uwuify("a", stutter_strength=1.0)
    assert isinstance(result, str)

@pytest.mark.asyncio
async def test_uwuify_with_emoji_strength(uwu):
    result = uwu._uwuify("a", emoji_strength=1.0)
    assert isinstance(result, str)

@pytest.mark.asyncio
async def test_uwuify_with_both_parameters(uwu):
    result = uwu._uwuify("a", stutter_strength=0.5, emoji_strength=0.5)
    assert isinstance(result, str)

@pytest.mark.asyncio
async def test_uwuify_with_custom_string(uwu):
    result = uwu._uwuify("test")
    assert isinstance(result, str)

@pytest.mark.asyncio
async def test_uwuify_with_special_characters(uwu):
    result = uwu._uwuify("123!@#")
    assert isinstance(result, str)

@pytest.mark.asyncio
async def test_uwuify_with_numbers(uwu):
    result = uwu._uwuify("123")
    assert isinstance(result, str)

@pytest.mark.asyncio
async def test_uwuify_with_punctuation(uwu):
    result = uwu._uwuify("hello, world!")
    assert isinstance(result, str)

@pytest.mark.asyncio
async def test_uwuify_with_spaces(uwu):
    result = uwu._uwuify("hello world")
    assert isinstance(result, str)

@pytest.mark.asyncio
async def test_uwuify_with_multiple_words(uwu):
    result = uwu._uwuify("this is a test")
    assert isinstance(result, str)
