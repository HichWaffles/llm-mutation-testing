import pytest
from hypothesis import given, strategies as st

# Import the tqdm class from its internal module
from tqdm._tqdm import tqdm


def make_tqdm(iterable=None, total=None):
    """
    Helper to create a tqdm instance with minimal side effects.
    The `disable` flag prevents actual rendering.
    """
    return tqdm(iterable=iterable, total=total, disable=True)


# ----------------------------------------------------------------------
# Direct tests for explicit behaviours
# ----------------------------------------------------------------------
def test_bool_with_positive_total():
    t = make_tqdm(total=5, iterable=None)
    assert bool(t) is True
    assert t.__bool__() is True
    assert t.__nonzero__() is True


def test_bool_with_zero_total():
    t = make_tqdm(total=0, iterable=[1, 2, 3])
    assert bool(t) is False
    assert t.__bool__() is False
    assert t.__nonzero__() is False


def test_bool_with_negative_total():
    t = make_tqdm(total=-3, iterable=[1])
    assert bool(t) is False
    assert t.__bool__() is False
    assert t.__nonzero__() is False


def test_bool_with_iterable_truthy():
    t = make_tqdm(iterable=[0, 1, 2], total=None)
    assert bool(t) is True
    assert t.__bool__() is True
    assert t.__nonzero__() is True


def test_bool_with_iterable_falsy():
    t = make_tqdm(iterable=[], total=None)
    assert bool(t) is False
    assert t.__bool__() is False
    assert t.__nonzero__() is False


def test_bool_with_generator_iterable():
    gen = (i for i in range(3))
    t = make_tqdm(iterable=gen, total=None)
    # bool of a generator object is always True (it's a non‑empty object)
    assert bool(t) is True
    assert t.__bool__() is True
    assert t.__nonzero__() is True


def test_bool_no_iterable_no_total_raises():
    t = make_tqdm(iterable=None, total=None)
    with pytest.raises(TypeError) as exc:
        bool(t)
    assert "Boolean cast is undefined" in str(exc.value)

    with pytest.raises(TypeError):
        t.__bool__()

    with pytest.raises(TypeError):
        t.__nonzero__()


# ----------------------------------------------------------------------
# Property‑based test covering all branches
# ----------------------------------------------------------------------
@given(
    total=st.one_of(
        st.none(),
        st.integers(min_value=-10, max_value=10),
        st.floats(min_value=-10, max_value=10, allow_nan=False, allow_infinity=False),
    ),
    iterable=st.one_of(
        st.none(),
        st.lists(st.integers()),  # empty or non‑empty list
    ),
)
def test_bool_logic_matches_spec(total, iterable):
    """
    Verify that tqdm.__bool__ follows the documented logic:
      * If total is not None → return total > 0
      * Else if iterable is None → raise TypeError
      * Else → return bool(iterable)
    """
    t = make_tqdm(iterable=iterable, total=total)

    if total is not None:
        expected = total > 0
        assert bool(t) == expected
        assert t.__bool__() == expected
        assert t.__nonzero__() == expected
    else:
        if iterable is None:
            with pytest.raises(TypeError):
                bool(t)
            with pytest.raises(TypeError):
                t.__bool__()
            with pytest.raises(TypeError):
                t.__nonzero__()
        else:
            expected = bool(iterable)
            assert bool(t) == expected
            assert t.__bool__() == expected
            assert t.__nonzero__() == expected
