import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from youtube_dl.utils import sanitize_url
import itertools
import random

def create_ie_result(extractor='example', id_='playlist'):
    return {'extractor': extractor, 'id': id_, '_type': 'playlist'}




