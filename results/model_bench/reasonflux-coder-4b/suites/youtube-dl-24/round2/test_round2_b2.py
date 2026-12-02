import pytest
from youtube_dl.utils import _match_one, parse_filesize




# EQUIVALENT: M18: No exception on invalid int parsing (original raises ValueError)

@pytest.mark.parametrize("filter_part", ["key=intval+X", "key=intval-XX"])
def test_parse_filesize_invalid_intval(filter_part):
    with pytest.raises(ValueError):
        _match_one(filter_part, {})


# EQUIVALENT: M19: Syntax error in message formatting - no impact on logic or testing
# EQUIVALENT: M20: Message is wrapped but unchanged content - still same error raised


