import pytest
from bot.exts.fun.uwu import Emoji
from typing import Optional, Tuple

@pytest.mark.parametrize("match, expected", [
    # Valid match with third element as decimal
    ( ("a", "name", "123"), Emoji ),
    ( ("a", "name", "12"), Emoji ),
    ( ("a", "name", "0"), Emoji ),
    ( ("a", "name", "00"), Emoji ),
    ( ("a", "name", "1234"), Emoji ),
    # Invalid match: third not decimal
    ( ("a", "name", "abc"), None ),
    ( ("a", "name", "12a"), None ),
    # Invalid match: length not 3
    ( (), None ),
    ( ("a", "name"), None ),
    ( ("a", "name", "123", "extra"), None ),
    # First element not "a"
    ( ("b", "name", "123"), Emoji ),
    # First element "a" but third is not decimal
    ( ("a", "name", "12x"), None ),
    # First element "a" and third is decimal but empty
    ( ("a", "name", ""), None ),
    # First element "a" and third is "0"
    ( ("a", "name", "0"), Emoji ),
    # First element "a" and third is "1"
    ( ("a", "name", "1"), Emoji ),
])
def test_from_match(match: Tuple[str, str, str], expected: Optional[Emoji]) -> None:
    result = Emoji.from_match(match)
    if expected is not None:
        assert isinstance(result, Emoji)
    else:
        assert result is None
