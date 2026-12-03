import pytest
from youtube_dl.utils import urljoin
from hypothesis import given, strategies as st

# Normal inputs
@given(base=st.text(), path=st.text())
def test_urljoin_normal(base, path):
    result = urljoin(base, path)
    assert isinstance(result, str) or result is None

# Edge cases
@given(base=st.text(), path=st.text())
def test_urljoin_empty_path(base, path):
    result = urljoin(base, '')
    assert result is None

@given(base=st.text(), path=st.text())
def test_urljoin_empty_base(base, path):
    result = urljoin('', path)
    assert result is None

@given(base=st.text(), path=st.text())
def test_urljoin_none_path(base, path):
    result = urljoin(base, None)
    assert result is None

@given(base=st.text(), path=st.text())
def test_urljoin_none_base(base, path):
    result = urljoin(None, path)
    assert result is None

# Error paths
@given(base=st.text(), path=st.text())
def test_urljoin_invalid_path(base, path):
    result = urljoin(base, 'invalid://path')
    assert result == 'invalid://path'

@given(base=st.text(), path=st.text())
def test_urljoin_invalid_base(base, path):
    result = urljoin('invalid://base', path)
    assert result is None

# Boundary values
@given(base=st.text(), path=st.text())
def test_urljoin_boundary_path(base, path):
    result = urljoin(base, 'a' * 1000)
    assert isinstance(result, str) or result is None

@given(base=st.text(), path=st.text())
def test_urljoin_boundary_base(base, path):
    result = urljoin('a' * 1000, path)
    assert isinstance(result, str) or result is None

# Property tests
@given(base=st.text(), path=st.text())
def test_urljoin_idempotence(base, path):
    result1 = urljoin(base, path)
    result2 = urljoin(base, result1)
    assert result1 == result2

@given(base=st.text(), path=st.text())
def test_urljoin_round_trip(base, path):
    result = urljoin(base, path)
    if result is not None:
        result2 = urljoin(result, path)
        assert result2 == result
