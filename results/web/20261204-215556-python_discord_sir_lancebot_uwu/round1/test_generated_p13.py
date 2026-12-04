import pytest
from unittest.mock import MagicMock
from bot.exts.fun.uwu import Uwu, EMOJI_REPLACE

@pytest.fixture
def bot():
    return MagicMock()

@pytest.fixture
def uwu_instance(bot):
    return Uwu(bot)

def test_empty_input(uwu_instance):
    result = uwu_instance._uwu_emojis("")
    assert result == ""

def test_single_char_not_match(uwu_instance):
    result = uwu_instance._uwu_emojis("a")
    assert result == "a"

def test_single_char_l(uwu_instance):
    result = uwu_instance._uwu_emojis("l")
    assert result == "l"

def test_single_char_r(uwu_instance):
    result = uwu_instance._uwu_emojis("r")
    assert result == "r"

def test_two_chars_lr(uwu_instance):
    result = uwu_instance._uwu_emojis("lr")
    assert result == "lr"

def test_two_chars_rl(uwu_instance):
    result = uwu_instance._uwu_emojis("rl")
    assert result == "rl"

def test_two_chars_ll(uwu_instance):
    result = uwu_instance._uwu_emojis("ll")
    assert result == "ll"

def test_input_with_whitespace_and_letter(uwu_instance):
    result = uwu_instance._uwu_emojis(" 😢")
    assert result == " :crying_cat_face:"

def test_input_with_multiple_whitespace_and_letters(uwu_instance):
    input_str = "test 😢 test"
    expected = "test :crying_cat_face: test"
    result = uwu_instance._uwu_emojis(input_str)
    assert result == expected

def test_uwu_emojis_replaces_emoji(uwu_instance):
    input_str = "😐"
    expected = ":cat:"
    result = uwu_instance._uwu_emojis(input_str)
    assert result == expected

def test_uwu_emojis_replaces_emoji_with_multiple_replacements(uwu_instance):
    input_str = "😢😂"
    expected = ":crying_cat_face::joy_cat:"
    result = uwu_instance._uwu_emojis(input_str)
    assert result == expected

def test_uwu_emojis_replaces_emoji_with_complex_replacement(uwu_instance):
    input_str = "🥺"
    expected = ":pleading_face::point_right::point_left:"
    result = uwu_instance._uwu_emojis(input_str)
    assert result == expected

def test_uwu_emojis_replaces_emoji_with_multiple_occurrences(uwu_instance):
    input_str = "😢😢"
    expected = ":crying_cat_face::crying_cat_face:"
    result = uwu_instance._uwu_emojis(input_str)
    assert result == expected

def test_uwu_emojis_replaces_emoji_with_other_replacement(uwu_instance):
    input_str = "😍"
    expected = ":heart_eyes_cat:"
    result = uwu_instance._uwu_emojis(input_str)
    assert result == expected

def test_uwu_emojis_replaces_emoji_with_smile_cat(uwu_instance):
    input_str = "😀"
    expected = ":smiley_cat:"
    result = uwu_instance._uwu_emojis(input_str)
    assert result == expected

def test_uwu_emojis_replaces_emoji_with_smirk_cat(uwu_instance):
    input_str = "😏"
    expected = ":smirk_cat:"
    result = uwu_instance._uwu_emojis(input_str)
    assert result == expected

def test_uwu_emojis_replaces_emoji_with_scream_cat(uwu_instance):
    input_str = "😱"
    expected = ":scream_cat:"
    result = uwu_instance._uwu_emojis(input_str)
    assert result == expected

def test_uwu_emojis_replaces_emoji_with_smile_cat_and_other(uwu_instance):
    input_str = "😆🙂"
    expected = ":smile_cat::smiley_cat:"
    result = uwu_instance._uwu_emojis(input_str)
    assert result == expected

def test_uwu_emojis_replaces_emoji_with_pouting_cat(uwu_instance):
    input_str = "😠"
    expected = ":pouting_cat:"
    result = uwu_instance._uwu_emojis(input_str)
    assert result == expected

def test_uwu_emojis_replaces_emoji_with_kissing_cat(uwu_instance):
    input_str = "😗"
    expected = ":kissing_cat:"
    result = uwu_instance._uwu_emojis(input_str)
    assert result == expected
