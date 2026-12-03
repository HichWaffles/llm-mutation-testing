import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from youtube_dl.utils import sanitize_url

# Test for mutant M540: enumerate(entries, 0) instead of enumerate(entries, 1)

# Test for mutant M545: for i, entry in [] instead of for i, entry in enumerate(entries, 1)
