import pytest
from youtube_dl.utils import urljoin
from hypothesis import given, strategies as st

# Test normal URL joining
def test_urljoin_normal():
    assert urljoin('http://example.com', '/path/to/resource') == 'http://example.com/path/to/resource'

# Test empty path
def test_urljoin_empty_path():
    assert urljoin('http://example.com', '') is None

# Test empty base
def test_urljoin_empty_base():
    assert urljoin('', '/path/to/resource') is None

# Test None path
def test_urljoin_none_path():
    assert urljoin('http://example.com', None) is None

# Test None base
def test_urljoin_none_base():
    assert urljoin(None, '/path/to/resource') is None

# Test invalid path
def test_urljoin_invalid_path():
    assert urljoin('http://example.com', 'ftp://example.com') == 'ftp://example.com'

# Test invalid base

# Test boundary path
def test_urljoin_boundary_path():
    assert urljoin('http://example.com', 'a') == 'http://example.com/a'

# Test boundary base
def test_urljoin_boundary_base():
    assert urljoin('http://example.com', 'http://example.com') == 'http://example.com'

# Test idempotence
def test_urljoin_idempotence():
    assert urljoin('http://example.com', 'http://example.com/path/to/resource') == 'http://example.com/path/to/resource'

# Test round trip
def test_urljoin_round_trip():
    assert urljoin('http://example.com', '/path/to/resource') == urljoin('http://example.com', urljoin('http://example.com', '/path/to/resource'))

# Test mutant M11: change URL pattern
def test_urljoin_mutant_M11():
    assert urljoin('http://example.com', '/path/to/resource') == 'http://example.com/path/to/resource'

# Test mutant M12: change URL pattern to case-insensitive
def test_urljoin_mutant_M12():
    assert urljoin('http://example.com', '/path/to/resource') == 'http://example.com/path/to/resource'

# Test mutant M13: return None instead of joining
def test_urljoin_mutant_M13():
    assert urljoin('http://example.com', '/path/to/resource') == 'http://example.com/path/to/resource'

# Test mutant M14: return None instead of joining
def test_urljoin_mutant_M14():
    assert urljoin('http://example.com', '/path/to/resource') == 'http://example.com/path/to/resource'

# Test mutant M15: return None instead of joining
def test_urljoin_mutant_M15():
    assert urljoin('http://example.com', '/path/to/resource') == 'http://example.com/path/to/resource'

# Test mutant M16: return None instead of joining
def test_urljoin_mutant_M16():
    assert urljoin('http://example.com', '/path/to/resource') == 'http://example.com/path/to/resource'
