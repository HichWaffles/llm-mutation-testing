import re

import pytest
import urllib.parse
from hypothesis import given, strategies as st

from youtube_dl.utils import urljoin


def test_path_bytes_decoding():
    base = "http://example.com/dir/"
    path_bytes = b"subpage.html"
    assert urljoin(base, path_bytes) == urllib.parse.urljoin(base, "subpage.html")


def test_path_bytes_empty_after_decode():
    base = "http://example.com/"
    path_bytes = b""
    assert urljoin(base, path_bytes) is None


@pytest.mark.parametrize("invalid_path", [None, 123, b"", "", []])
def test_invalid_path_types(invalid_path):
    base = "http://example.com/"
    assert urljoin(base, invalid_path) is None


@pytest.mark.parametrize(
    "path",
    [
        "http://other.com/page",
        "https://secure.com/",
        "//protocol.relative.com/resource",
    ],
)
def test_path_absolute_url_returns_unchanged(path):
    base = "http://example.com/"
    assert urljoin(base, path) == path


def test_base_bytes_decoding_and_join():
    base_bytes = b"http://example.com/dir/"
    path = "sub/page.html"
    assert urljoin(base_bytes, path) == urllib.parse.urljoin(
        "http://example.com/dir/", path
    )


@pytest.mark.parametrize(
    "invalid_base",
    [None, 123, b"", "", "not a url", "ftp://example.com"],
)
def test_invalid_base_returns_none(invalid_base):
    path = "relative"
    assert urljoin(invalid_base, path) is None


@pytest.mark.parametrize(
    "base,path,expected",
    [
        ("http://example.com/dir", "sub", "http://example.com/sub"),
        ("http://example.com/dir/", "sub", "http://example.com/dir/sub"),
        ("http://example.com/dir", "/sub", "http://example.com/sub"),
        ("http://example.com/dir/", "/sub", "http://example.com/sub"),
    ],
)
def test_join_with_trailing_and_leading_slashes(base, path, expected):
    assert urljoin(base, path) == expected


# ----------------------------------------------------------------------
# Property‑based tests
# ----------------------------------------------------------------------
@given(
    # Require a netloc that contains at least one dot and only characters
    # safe for urllib parsing (letters, digits, hyphen, dot).
    base=st.from_regex(
        r"^(?:https?:)?//[A-Za-z0-9.-]+\.[A-Za-z0-9.-]+(?:/[^/]*)*/?$",
        fullmatch=True,
    ),
    path=st.text(min_size=1).filter(lambda p: not re.match(r"^(?:https?:)?//", p)),
)
def test_urljoin_preserves_scheme_and_netloc(base, path):
    """
    For any syntactically valid base URL (http/https or protocol‑relative) that
    urllib.parse.urljoin can handle, and any relative path that does not look
    like an absolute URL, urljoin should return a URL that keeps the base's
    netloc. For scheme‑bearing bases the scheme must also be preserved; for
    protocol‑relative bases the result should remain protocol‑relative.
    """
    result = urljoin(base, path)

    # The implementation never returns None for the generated inputs
    assert result is not None

    # Normalise protocol‑relative bases for parsing
    if base.startswith("//"):
        # Result should also be protocol‑relative
        assert result.startswith("//")
        # Compare netlocs after adding a dummy scheme for parsing
        parsed_base = urllib.parse.urlparse("http:" + base)
        parsed_res = urllib.parse.urlparse("http:" + result)
        assert parsed_res.netloc == parsed_base.netloc
    else:
        # Base includes a scheme; both scheme and netloc must be preserved
        parsed_base = urllib.parse.urlparse(base)
        parsed_res = urllib.parse.urlparse(result)
        assert parsed_res.scheme == parsed_base.scheme
        assert parsed_res.netloc == parsed_base.netloc
