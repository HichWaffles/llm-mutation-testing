import pytest
from unittest.mock import MagicMock, AsyncMock
from bot.exts.fun.uwu import Uwu, REGEX_STUTTER

# Define a bot fixture to be used in the tests
@pytest.fixture
def bot():
    return MagicMock(spec=object)  # Mock the Bot class

@pytest.fixture
def uwu(bot):
    return Uwu(bot=bot)

def test_stutter_returns_input_as_is(uwu):
    # Test with strength 0 and input "a"
    result = uwu._stutter(0.0, "a")
    assert result == "a"

def test_stutter_with_strength_1_and_input_a(uwu):
    result = uwu._stutter(1.0, "a")
    assert result == "a"

def test_stutter_with_strength_0_and_input_space_a(uwu):
    result = uwu._stutter(0.0, " a")
    assert result == " a"

def test_stutter_with_strength_1_and_input_space_a(uwu):
    result = uwu._stutter(1.0, " a")
    assert result == " a-a"

def test_stutter_with_strength_0_and_input_b(uwu):
    result = uwu._stutter(0.0, "b")
    assert result == "b"

def test_stutter_with_strength_1_and_input_b(uwu):
    result = uwu._stutter(1.0, "b")
    assert result == "b"

def test_stutter_with_strength_0_and_input_c(uwu):
    result = uwu._stutter(0.0, "c")
    assert result == "c"

def test_stutter_with_strength_1_and_input_c(uwu):
    result = uwu._stutter(1.0, "c")
    assert result == "c"

def test_stutter_with_strength_0_and_input_empty_string(uwu):
    result = uwu._stutter(0.0, "")
    assert result == ""

def test_stutter_with_strength_1_and_input_empty_string(uwu):
    result = uwu._stutter(1.0, "")
    assert result == ""

def test_stutter_with_strength_0_and_input_space(uwu):
    result = uwu._stutter(0.0, " ")
    assert result == " "

def test_stutter_with_strength_1_and_input_space(uwu):
    result = uwu._stutter(1.0, " ")
    assert result == " "

def test_stutter_with_strength_0_and_input_abc(uwu):
    result = uwu._stutter(0.0, "abc")
    assert result == "abc"

def test_stutter_with_strength_1_and_input_abc(uwu):
    result = uwu._stutter(1.0, "abc")
    assert result == "abc"
