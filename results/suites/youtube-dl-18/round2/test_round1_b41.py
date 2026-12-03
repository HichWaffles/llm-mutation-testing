import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from youtube_dl.utils import sanitize_url
import itertools
import random






@pytest.fixture(scope="module")
def PagedList():
    class MockPagedList(list):
        def getslice(self, start, end):
            return self[start:end]
        
        @property
        def total_pages(self):
            return (len(self) // page_size) + bool(len(self) % page_size)
            
        def __init__(self, *args, **kwargs):
            super(MockPagedList, self).__init__(*args, **kwargs)
    
    yield MockPagedList

# Add fixture and parameterization as needed here...
