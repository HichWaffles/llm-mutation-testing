import pytest
from unittest.mock import MagicMock

class Emoji:
    def __init__(self, animated, name, uid):
        self.animated = animated
        self.name = name
        self.uid = uid

    def __str__(self):
        anim_bit = "a" if self.animated else ""
        return f"<{anim_bit}:{self.name}:{self.uid}>"

def test_emoji_str_animated_true():
    emoji = Emoji(animated=True, name="test", uid=123)
    assert str(emoji) == "<a:test:123>"

def test_emoji_str_animated_false():
    emoji = Emoji(animated=False, name="test", uid=123)
    assert str(emoji) == "<:test:123>"

def test_emoji_str_animated_true_with_other_name_and_uid():
    emoji = Emoji(animated=True, name="abc", uid=456)
    assert str(emoji) == "<a:abc:456>"

def test_emoji_str_animated_false_with_other_name_and_uid():
    emoji = Emoji(animated=False, name="abc", uid=456)
    assert str(emoji) == "<:abc:456>"

def test_emoji_str_animated_true_with_empty_name():
    emoji = Emoji(animated=True, name="", uid=123)
    assert str(emoji) == "<a::123>"

def test_emoji_str_animated_false_with_empty_name():
    emoji = Emoji(animated=False, name="", uid=123)
    assert str(emoji) == "<::123>"

def test_emoji_str_animated_true_with_non_decimal_id():
    emoji = Emoji(animated=True, name="test", uid="abc")
    assert str(emoji) == "<a:test:abc>"

def test_emoji_str_animated_false_with_non_decimal_id():
    emoji = Emoji(animated=False, name="test", uid="abc")
    assert str(emoji) == "<:test:abc>"

def test_emoji_str_animated_true_with_special_characters():
    emoji = Emoji(animated=True, name="!@#$$%", uid="123")
    assert str(emoji) == "<a:!@#$$%:123>"

def test_emoji_str_animated_false_with_special_characters():
    emoji = Emoji(animated=False, name="!@#$$%", uid="123")
    assert str(emoji) == "<:!@#$$%:123>"

def test_emoji_str_animated_true_with_non_decimal_id_and_special_characters():
    emoji = Emoji(animated=True, name="!@#$$%", uid="abc123")
    assert str(emoji) == "<a:!@#$$%:abc123>"

def test_emoji_str_animated_false_with_non_decimal_id_and_special_characters():
    emoji = Emoji(animated=False, name="!@#$$%", uid="abc123")
    assert str(emoji) == "<:!@#$$%:abc123>"

# Removed mutant tests as they are based on incorrect code and not part of the reference implementation
