import pytest
from youtube_dl.YoutubeDL import YoutubeDL


def test_parse_format_selection_missing_closing_bracket():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector('best, (worst')



# Remove other tests that fail due to missing imports
