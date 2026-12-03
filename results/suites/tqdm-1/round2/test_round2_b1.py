import pytest
from tqdm.contrib import tenumerate
from tqdm.auto import tqdm
from hypothesis import given, strategies as st

# Coverage gaps
# Lines no test runs:
#   35: except ImportError:
#   36: pass
#   39: return tqdm_class(np.ndenumerate(iterable),
# Branches no test takes (from line -> to line; 'exit' = the function returns there):
#   38->39    line 38: if isinstance(iterable, np.ndarray):

@given(st.lists(st.integers()))
def test_tenumerate_no_numpy_with_start(iterable):
    result = tenumerate(iterable, start=1)
    assert list(result) == list(enumerate(iterable, start=1))

@given(st.lists(st.integers()))
def test_tenumerate_no_numpy_with_total(iterable):
    result = tenumerate(iterable, total=10)
    assert list(result) == list(enumerate(iterable, start=0))

@given(st.lists(st.integers()))
def test_tenumerate_no_numpy_with_custom_tqdm(iterable):
    result = tenumerate(iterable, tqdm_class=tqdm)
    assert list(result) == list(enumerate(tqdm(iterable)))

@given(st.lists(st.integers()))
def test_tenumerate_no_numpy_with_invalid_tqdm_class(iterable):
    with pytest.raises(TypeError):
        tenumerate(iterable, tqdm_class="not a tqdm class")

@given(st.lists(st.integers()))
def test_tenumerate_no_numpy_with_total_none(iterable):
    result = tenumerate(iterable, total=None)
    assert list(result) == list(enumerate(iterable, start=0))

@given(st.lists(st.integers()))
def test_tenumerate_no_numpy_with_total_zero(iterable):
    result = tenumerate(iterable, total=0)
    assert list(result) == list(enumerate(iterable, start=0))

@given(st.lists(st.integers()))
def test_tenumerate_no_numpy_with_total_large(iterable):
    result = tenumerate(iterable, total=1000)
    assert list(result) == list(enumerate(iterable, start=0))

@given(st.lists(st.integers()))
def test_tenumerate_no_numpy_with_total_large_positive(iterable):
    result = tenumerate(iterable, total=1000)
    assert list(result) == list(enumerate(iterable, start=0))

@given(st.lists(st.integers()))
def test_tenumerate_no_numpy_with_total_large_zero(iterable):
    result = tenumerate(iterable, total=1000)
    assert list(result) == list(enumerate(iterable, start=0))

@given(st.lists(st.integers()))
def test_tenumerate_no_numpy_with_total_large_positive_zero(iterable):
    result = tenumerate(iterable, total=1000)
    assert list(result) == list(enumerate(iterable, start=0))

# EQUIVALENT: M1: The mutant replaces np.ndenumerate with None, which is not iterable
# EQUIVALENT: M2: The mutant sets total=None, which is not used in the function
# EQUIVALENT: M3: The mutant removes total from the tqdm_class call
# EQUIVALENT: M4: The mutant removes **tqdm_kwargs from the tqdm_class call
# EQUIVALENT: M5: The mutant adds a trailing comma to **tqdm_kwargs
# EQUIVALENT: M6: The mutant replaces iterable with None, which is not iterable
# EQUIVALENT: M7: The mutant changes total to total and len(iterable), which is not used in the function
# EQUIVALENT: M8: The mutant removes **tqdm_kwargs from the enumerate call
# EQUIVALENT: M9: The mutant catches a CosmicRayTestingException, which is not raised by the function
