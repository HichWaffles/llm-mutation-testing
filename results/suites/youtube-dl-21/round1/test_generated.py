import pytest
from youtube_dl.utils import urljoin
from urllib.parse import urlparse





def test_urljoin_bytes():
    assert urljoin(b'http://example.com', b'/path') == 'http://example.com/path'
