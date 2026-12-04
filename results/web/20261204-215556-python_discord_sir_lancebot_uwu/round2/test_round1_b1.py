import pytest
from bot.exts.fun.uwu import Emoji

def test_emoji_str_animated_true():
    emoji = Emoji(name="test", uid="123", animated=True)
    assert str(emoji) == "<a:test:123>"

def test_emoji_str_animated_false():
    emoji = Emoji(name="test", uid="123", animated=False)
    assert str(emoji) == "<:test:123>"

def test_emoji_str_animated_true_with_other_name():
    emoji = Emoji(name="cat", uid="456", animated=True)
    assert str(emoji) == "<a:cat:456>"

def test_emoji_str_animated_false_with_other_name():
    emoji = Emoji(name="dog", uid="789", animated=False)
    assert str(emoji) == "<:dog:789>"

# EQUIVALENT: M1: The mutant makes anim_bit always empty, so for any animated value, it's empty. The original code has anim_bit as "a" when animated is True. So tests with animated=True will fail on M1.
# EQUIVALENT: M2: The mutant replaces "a" with "XXaXX" when animated is True, so tests with animated=True will have different strings.
# EQUIVALENT: M3: The mutant changes "a" to "A" when animated is True, so tests with animated=True will have "A" instead of "a".
