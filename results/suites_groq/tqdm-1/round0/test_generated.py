import builtins
import pytest
from hypothesis import given, strategies as st

# Import the function under test
from tqdm.contrib import tenumerate

# ----------------------------------------------------------------------
# Helper dummy tqdm class to capture arguments and behave like an iterator
# ----------------------------------------------------------------------
class DummyTqdm:
    """
    Minimal stand‑in for tqdm classes.

    It records the iterable and any keyword arguments it receives,
    and simply yields the items from the iterable unchanged.
    """
    last_instance = None  # will hold the most‑recent instance for inspection

    def __init__(self, iterable, **kwargs):
        self.iterable = iterable
        self.kwargs = kwargs
        DummyTqdm.last_instance = self

    def __iter__(self):
        return iter(self.iterable)

    # tqdm objects are often queried for length; provide it for convenience
    def __len__(self):
        return len(self.iterable)


# ----------------------------------------------------------------------
# Basic functional tests for list/tuple iterables
# ----------------------------------------------------------------------
def test_tenumerate_basic_list():
    data = ["a", "b", "c"]
    result = list(tenumerate(data, tqdm_class=DummyTqdm))
    expected = list(enumerate(data, start=0))
    assert result == expected
    # DummyTqdm should have been instantiated with the original iterable
    dummy_instance = DummyTqdm.last_instance
    assert isinstance(dummy_instance, DummyTqdm)
    assert dummy_instance.iterable is data
    assert dummy_instance.kwargs == {}


def test_tenumerate_start_parameter():
    data = [10, 20, 30]
    start = -3
    result = list(tenumerate(data, start=start, tqdm_class=DummyTqdm))
    expected = list(enumerate(data, start=start))
    assert result == expected
    dummy_instance = DummyTqdm.last_instance
    assert dummy_instance.iterable is data


def test_tenumerate_passes_tqdm_kwargs():
    data = [1, 2, 3]
    result = list(
        tenumerate(
            data,
            tqdm_class=DummyTqdm,
            desc="mydesc",
            colour="green",
        )
    )
    # Ensure the iterator works as normal
    assert result == list(enumerate(data, start=0))
    # Inspect the DummyTqdm instance used internally
    dummy_instance = DummyTqdm.last_instance
    assert dummy_instance.kwargs["desc"] == "mydesc"
    assert dummy_instance.kwargs["colour"] == "green"
    assert dummy_instance.iterable is data


# ----------------------------------------------------------------------
# Attempt to import numpy; if unavailable, skip numpy‑specific tests
# ----------------------------------------------------------------------
try:
    import numpy as np
    _HAS_NUMPY = True
except Exception:  # pragma: no cover
    _HAS_NUMPY = False
    np = None  # type: ignore


# ----------------------------------------------------------------------
# Tests for numpy.ndarray handling
# ----------------------------------------------------------------------
@pytest.mark.skipif(not _HAS_NUMPY, reason="numpy not installed")
def test_tenumerate_numpy_ndarray_without_total():
    arr = np.arange(6).reshape(2, 3)  # shape (2, 3)
    result = list(tenumerate(arr, tqdm_class=DummyTqdm))
    expected = list(np.ndenumerate(arr))
    assert result == expected
    dummy_instance = DummyTqdm.last_instance
    # total should default to len(arr) i.e. size of first dimension (2)
    assert dummy_instance.kwargs["total"] == len(arr)
    # the iterable passed to DummyTqdm is the nd‑enumerator
    assert hasattr(dummy_instance.iterable, "__next__")


@pytest.mark.skipif(not _HAS_NUMPY, reason="numpy not installed")
def test_tenumerate_numpy_ndarray_with_total():
    arr = np.array([7, 8, 9])
    custom_total = 123
    result = list(tenumerate(arr, total=custom_total, tqdm_class=DummyTqdm))
    expected = list(np.ndenumerate(arr))
    assert result == expected
    dummy_instance = DummyTqdm.last_instance
    assert dummy_instance.kwargs["total"] == custom_total
    assert hasattr(dummy_instance.iterable, "__next__")


@pytest.mark.skipif(not _HAS_NUMPY, reason="numpy not installed")
def test_tenumerate_numpy_non_ndarray_fallback():
    # A numpy scalar is not an ndarray; should fall back to enumerate path
    scalar = np.int64(42)
    result = list(tenumerate([scalar], tqdm_class=DummyTqdm))
    expected = list(enumerate([scalar], start=0))
    assert result == expected
    dummy_instance = DummyTqdm.last_instance
    assert dummy_instance.iterable == [scalar]


# ----------------------------------------------------------------------
# Property‑based tests for generic iterables
# ----------------------------------------------------------------------
@given(st.lists(st.integers()), st.integers(min_value=-5, max_value=5))
def test_tenumerate_property_lists(lst, start):
    result = list(tenumerate(lst, start=start, tqdm_class=DummyTqdm))
    expected = list(enumerate(lst, start=start))
    assert result == expected
    dummy_instance = DummyTqdm.last_instance
    assert dummy_instance.kwargs == {}  # no extra kwargs were supplied
    assert dummy_instance.iterable is lst


@pytest.mark.skipif(not _HAS_NUMPY, reason="numpy not installed")
@given(st.lists(st.integers()).filter(lambda x: len(x) > 0))
def test_tenumerate_property_numpy_arrays(arr_list):
    # Build a 1‑D numpy array from the list
    arr = np.array(arr_list)
    result = list(tenumerate(arr, tqdm_class=DummyTqdm))
    expected = list(np.ndenumerate(arr))
    assert result == expected
    dummy_instance = DummyTqdm.last_instance
    assert dummy_instance.kwargs["total"] == len(arr)
    assert hasattr(dummy_instance.iterable, "__next__")


# ----------------------------------------------------------------------
# Simulating ImportError for numpy to test the fallback path
# ----------------------------------------------------------------------
def test_tenumerate_numpy_import_error(monkeypatch):
    # Save the real __import__ to restore later
    real_import = builtins.__import__

    def fake_import(name, globals=None, locals=None, fromlist=(), level=0):
        if name == "numpy":
            raise ImportError("forced import error for testing")
        return real_import(name, globals, locals, fromlist, level)

    monkeypatch.setattr(builtins, "__import__", fake_import)

    # With numpy import failing, tenumerate should behave like the plain enumerate path
    data = ["x", "y"]
    result = list(tenumerate(data, tqdm_class=DummyTqdm))
    expected = list(enumerate(data, start=0))
    assert result == expected

    # Ensure that the dummy tqdm received the original iterable, not an ndarray iterator
    dummy_instance = DummyTqdm.last_instance
    assert dummy_instance.iterable is data
