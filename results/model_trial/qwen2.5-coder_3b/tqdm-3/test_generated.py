import pytest
from tqdm._tqdm import tqdm

def test_tqdm_bool():
    # Test with total set
    t = tqdm(total=10)
    assert bool(t) == True

    # Test with total not set but iterable is not None
    t = tqdm(iterable=range(10))
    assert bool(t) == True

    # Test with total not set but iterable is None
    t = tqdm()
    with pytest.raises(TypeError):
        bool(t)

def test_tqdm_nonzero():
    # Test with total set
    t = tqdm(total=10)
    assert t.__nonzero__() == True

    # Test with total not set but iterable is not None
    t = tqdm(iterable=range(10))
    assert t.__nonzero__() == True

    # Test with total not set but iterable is None
    t = tqdm()
    with pytest.raises(TypeError):
        t.__nonzero__()
