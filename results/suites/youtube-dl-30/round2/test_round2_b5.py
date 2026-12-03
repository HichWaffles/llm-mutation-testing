import pytest
import io
import tokenize
from youtube_dl.YoutubeDL import YoutubeDL






def test_syntax_errors():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector('best[ext=mp4]/best(')
