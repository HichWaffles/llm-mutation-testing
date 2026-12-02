import pytest
from unittest.mock import MagicMock, patch
import random
from bot.exts.fun.uwu import Uwu

# Mocking the random module to control its behavior in tests
    # Since mock_random can be set to any value, ensure that when strength is zero,
    # the return is original regardless of randomness (because 0 < rand is False almost all time)

@patch('random.random')
def test_stutter_with_strength_1_and_input_a(mock_random):
    # With strength=1.0, probability is high, so replacement may occur
    # Let's force mock_random to return a value less than 1.0 (e.g., 0.5) to trigger it
    mock_random.return_value = 0.5
    uwu = Uwu(MagicMock())
    match = MagicMock(group=lambda: "a")
    result = uwu._stutter_replace(match, strength=1.0)
    
    expected_result = f"{match.group()}-{match.group()[-1]}"
    assert result == expected_result

@patch('random.random')
def test_stutter_with_strength_1_and_input_b(mock_random):
    mock_random.return_value = 0.2
    uwu = Uwu(MagicMock())
    match = MagicMock(group=lambda: "b")
    result = uwu._stutter_replace(match, strength=1.0)
    
    expected_result = f"b-{match.group()[-1]}"  # 'b'[-1] is 'b'
    assert result == f"b-b"

@patch('random.random')
def test_stutter_with_strength_1_and_input_c(mock_random):
    mock_random.return_value = 0.3
    uwu = Uwu(MagicMock())
    match = MagicMock(group=lambda: "c")
    result = uwu._stutter_replace(match, strength=1.0)
    
    expected_result = f"c-c"
    assert result == expected_result

# Test for mutant M23 (replacing index+1 instead of -1) with input "ab"
@patch('random.random')
def test_mutant_m23_replaces_index_plus_one(mock_random):
    mock_random.return_value = 0.5
    uwu = Uwu(MagicMock())
    match = MagicMock(group=lambda: "ab")
    # Original code would do ab -> ab-b (since last char is b), but mutant uses [1], which is 'b', so same?
    # Wait original is [-1] and mutant is [+1]. For string "ab", length is 2.
    # So "-1" is index 1 ("b"), "+1" is also index 1("b"). Same result? Not sure why this mutation matters here.
    result = uwu._stutter_replace(match, strength=1.0)
    expected_original = "ab-b"
    expected_mutant = "ab-{}".format(match.group()[1])
