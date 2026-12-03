import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from youtube_dl.utils import sanitize_url
import itertools
import random


def iter_playlistitems(format):
    for string_segment in format.split(','):
        if '-' in string_segment:
            start, end = string_segment.split('-')
            for item in range(int(start), int(end) + 1):
                yield int(item)
        else:
            yield int(string_segment)


class MockYoutubeDL(YoutubeDL):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    @staticmethod
    def process_video_result(ie_result, download=True):
        return ie_result


