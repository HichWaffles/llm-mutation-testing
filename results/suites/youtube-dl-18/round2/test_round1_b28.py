import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from youtube_dl.utils import sanitize_url



def test_iter_playlistitems_mutant_M599():
    def iter_playlistitems(format):
        for string_segment in []:  # Mutant M599
            if '-' in string_segment:
                start, end = string_segment.split('-')
                for item in range(int(start), int(end) + 1):
                    yield int(item)
            else:
                yield int(string_segment)
    with pytest.raises(StopIteration):
        next(iter_playlistitems('1-2'))

