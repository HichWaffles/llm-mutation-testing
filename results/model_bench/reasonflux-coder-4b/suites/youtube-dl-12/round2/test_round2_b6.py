import re
import operator
import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def test_invalid_filter_spec_raises_value_error():
    with pytest.raises(ValueError, match=r"Invalid filter specification 'invalid'"):
        ydl = YoutubeDL()
        ydl._build_format_filter("invalid")


# EQUIVALENT: M51: operator | is invalid in string formatting
# EQUIVALENT: M52: operator & is invalid in string formatting
# EQUIVALENT: M53: operator & is invalid in string formatting
# EQUIVALENT: M54: operator ^ is invalid in string formatting
# EQUIVALENT: M55: operator ^ is invalid in string formatting
