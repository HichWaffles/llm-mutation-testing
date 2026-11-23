import pytest
from hypothesis import given, strategies as st

# Import the tqdm class from its implementation module
from tqdm._tqdm import tqdm


# Helper classes to simulate various iterable behaviours
class ShapeOnly:
    """Iterable with only a .shape attribute."""
    def __init__(self, shape):
        self.shape = shape


class ShapeAndLen:
    """Iterable with both .shape and __len__, .shape should win."""
    def __init__(self, shape, data):
        self.shape = shape
        self._data = data

    def __len__(self):
        return len(self._data)


class LenOnly:
    """Iterable that only implements __len__."""
    def __init__(self, data):
        self._data = data

    def __len__(self):
        return len(self._data)


class NoLenNoShape:
    """Iterable that implements neither .shape nor __len__."""
    pass


def test_len_with_none_iterable_and_explicit_total():
    """When iterable is None, __len__ attempts to return total but the attribute is missing,
    so accessing len() raises AttributeError."""
    bar = tqdm(iterable=None, total=5, disable=True)
    with pytest.raises(AttributeError):
        len(bar)


def test_len_with_none_iterable_and_no_total():
    """When iterable is None and total is not given, __len__ raises AttributeError."""
    bar = tqdm(iterable=None, total=None, disable=True)
    with pytest.raises(AttributeError):
        len(bar)


def test_len_prefers_shape_over_total():
    """When iterable has a .shape attribute, __len__ returns shape[0] even if total is set."""
    iterable = ShapeOnly((10, 2))
    bar = tqdm(iterable=iterable, total=99, disable=True)
    assert len(bar) == 10


def test_len_shape_precedence_over_len():
    """When iterable has both .shape and __len__, .shape[0] is used."""
    iterable = ShapeAndLen(shape=(7, 3), data=[1, 2, 3])
    bar = tqdm(iterable=iterable, total=123, disable=True)
    assert len(bar) == 7  # shape[0] wins over __len__ and total


def test_len_uses_len_when_no_shape():
    """When iterable lacks .shape but implements __len__, that length is returned."""
    data = [0, 1, 2, 3, 4]
    iterable = LenOnly(data)
    bar = tqdm(iterable=iterable, total=999, disable=True)
    assert len(bar) == len(data)


def test_len_falls_back_to_total_when_no_shape_no_len():
    """When iterable has neither .shape nor __len__, __len__ falls back to total,
    but the attribute is not set, so len() raises TypeError."""
    iterable = NoLenNoShape()
    bar = tqdm(iterable=iterable, total=42, disable=True)
    with pytest.raises(TypeError):
        len(bar)


def test_len_falls_back_to_none_when_no_shape_no_len_and_no_total():
    """When iterable has neither .shape nor __len__ and total is None,
    __len__ returns None, causing TypeError when len() is called."""
    iterable = NoLenNoShape()
    bar = tqdm(iterable=iterable, total=None, disable=True)
    with pytest.raises(TypeError):
        len(bar)


@given(st.lists(st.integers()))
def test_len_matches_builtin_len_for_builtin_lists(lst):
    """Property test: for any list, tqdm.__len__ should equal built‑in len."""
    bar = tqdm(iterable=lst, total=None, disable=True)
    assert len(bar) == len(lst)


@given(
    st.tuples(st.integers(min_value=0, max_value=100), st.integers(min_value=0, max_value=100)),
    st.lists(st.integers())
)
def test_shape_precedence_property(shape_tuple, data):
    """
    Property test: for any object with a .shape attribute,
    tqdm.__len__ returns shape[0] regardless of the underlying data length.
    """
    iterable = ShapeAndLen(shape=shape_tuple, data=data)
    bar = tqdm(iterable=iterable, total=12345, disable=True)
    assert len(bar) == shape_tuple[0]
