from typing import Optional
from unittest.mock import MagicMock

class Emoji:
    def __init__(self, name, id, animated):
        self.name = name
        self.id = id
        self.animated = animated

    def __repr__(self):
        return f"Emoji(name={self.name}, id={self.id}, animated={self.animated})"

    @classmethod
    def from_match(cls, match: tuple[str, str, str]) -> Optional["Emoji"]:
        """Creates an Emoji from a regex match tuple."""
        if not match or len(match) != 3 or not match[2].isdecimal():
            return None
        return cls(match[1], int(match[2]), match[0] == "a")

# Test for mutant M8: first argument is None

# Test for mutant M9: second argument is None

# Test for mutant M10: third argument is None

# Test for mutant M11: first argument is int(match[2])

# Test for mutant M12: second argument is match[0] == "a"
def test_from_match_returns_emoji_with_id_as_animated():
    match = ("a", "name", "123")
    result = Emoji.from_match(match)
    assert result is not None
    assert result.name == "name"
    assert result.id == 123
    assert result.animated == (match[0] == "a")  # Mutant M12 uses animated instead of id
    assert result.animated is True

# Test for mutant M13: third argument is missing

# Test for mutant M14: first argument is match[2]

# Test for mutant M15: third argument is match[1] == "a"

# Test for mutant M16: third argument is match[0] != "a"
