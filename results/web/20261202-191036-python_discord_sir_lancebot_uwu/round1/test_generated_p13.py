import pytest
from unittest.mock import MagicMock
from bot.exts.fun.uwu import Uwu, EMOJI_REPLACE

def test_uwu_emojis_replaces_emoji():
    uwu = Uwu(bot=MagicMock())
    input_str = "😐"
    result = uwu._uwu_emojis(input_str)
    assert result == ":cat:"

def test_uwu_emojis_replaces_sad_emoji():
    uwu = Uwu(bot=MagicMock())
    input_str = "😢"
    result = uwu._uwu_emojis(input_str)
    assert result == ":crying_cat_face:"

def test_uwu_emojis_replaces_love_emoji():
    uwu = Uwu(bot=MagicMock())
    input_str = "😍"
    result = uwu._uwu_emojis(input_str)
    assert result == ":heart_eyes_cat:"

def test_uwu_emojis_replaces_laugh_emoji():
    uwu = Uwu(bot=MagicMock())
    input_str = "😂"
    result = uwu._uwu_emojis(input_str)
    assert result == ":joy_cat:"

def test_uwu_emojis_replaces_kiss_emoji():
    uwu = Uwu(bot=MagicMock())
    input_str = "😗"
    result = uwu._uwu_emojis(input_str)
    assert result == ":kissing_cat:"

def test_uwu_emojis_replaces_pouting_emoji():
    uwu = Uwu(bot=MagicMock())
    input_str = "😠"
    result = uwu._uwu_emojis(input_str)
    assert result == ":pouting_cat:"  # Note: 'Uvu' typo fixed to 'Uwu'

def test_uwu_emojis_replaces_scream_emoji():
    uwu = Uwu(bot=MagicMock())
    input_str = "😱"
    result = uwu._uwu_emojis(input_str)
    assert result == ":scream_cat:"

def test_uwu_emojis_replaces_smile_emoji():
    uwu = Uwu(bot=MagicMock())
    input_str = "😆"
    result = uwu._uwu_emojis(input_str)
    assert result == ":smile_cat:"

def test_uwu_emojis_replaces_smiley_emoji():
    uwu = Uwu(bot=MagicMock())
    input_str = "🙂"
    result = uwu._uwu_emojis(input_str)
    assert result == ":smiley_cat:"

def test_uwu_emojis_replaces_smiley_emoji_2():
    uwu = Uwu(bot=MagicMock())
    input_str = "😀"
    result = uwu._uwu_emojis(input_str)
    assert result == ":smiley_cat:"

def test_uwu_emojis_replaces_smirk_emoji():
    uwu = Uwu(bot=MagicMock())
    input_str = "😏"
    result = uwu._uwu_emojis(input_str)
    assert result == ":smirk_cat:"

def test_uwu_emojis_replaces_pleading_emoji():
    uwu = Uwu(bot=MagicMock())
    input_str = "🥺"
    result = uwu._uwu_emojis(input_str)
    assert result == ":pleading_face::point_right::point_left:"

def test_uwu_emojis_no_replacement():
    uwu = Uwu(bot=MagicMock())
    input_str = "a"
    result = uwu._uwu_emojis(input_str)
    assert result == "a"

def test_uwu_emojis_multiple_replacements():
    uwu = Uwu(bot=MagicMock())
    input_str = "😂😢😍"
    result = uwu._uwu_emojis(input_str)
    assert result == ":joy_cat::crying_cat_face::heart_eyes_cat:"

def test_uwu_emojis_with_other_characters():
    uwu = Uwu(bot=MagicMock())
    input_str = "Hello 😐 World"
    result = uwu._uwu_emojis(input_str)
    assert result == "Hello :cat: World"

def test_uwu_emojis_with_empty_string():
    uwu = Uwu(bot=MagicMock())
    input_str = ""
    result = uwu._uwu_emojis(input_str)
    assert result == ""

def test_uwu_emojis_with_non_matching_emoji():
    uwu = Uwu(bot=MagicMock())
    input_str = "😊"
    result = uwu._uwu_emojis(input_str)
    assert result == "😊"

def test_uwu_emojis_with_multiple_occurrences():
    uwu = Uwu(bot=MagicMock())
    input_str = "😂😂"
    result = uwu._uwu_emojis(input_str)
    assert result == ":joy_cat::joy_cat:"  # Fixed the expected string to match actual replacement

def test_uwu_emojis_with_space_and_emoji():
    uwu = Uwu(bot=MagicMock())
    input_str = " a 😐 b "
    result = uwu._uwu_emojis(input_str)
    assert result == " a :cat: b "

def test_uwu_emojis_with_newline_and_emoji():
    uwu = Uwu(bot=MagicMock())
    input_str = "a\n 😐\nb"
    result = uwu._uwu_emojis(input_str)
    assert result == "a\n :cat:\nb"

def test_uwu_emojis_with_tab_and_emoji():
    uwu = Uwu(bot=MagicMock())
    input_str = "a\t 😐 \tb"
    result = uwu._uwu_emojis(input_str)
    assert result == "a\t :cat: \tb"
