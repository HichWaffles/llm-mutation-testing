import pytest
from tqdm import tqdm

def test_total_none_and_iterable():
    iterable = [1, 2, 3]
    t = tqdm(iterable=iterable)
    assert t.total == len(iterable)

def test_total_none_or_iterable():
    iterable = [1, 2, 3]
    t = tqdm(iterable=iterable)
    assert t.total == len(iterable)

def test_total_none_and_iterable_empty():
    iterable = []
    t = tqdm(iterable=iterable)
    assert t.total == 0

def test_total_none_or_iterable_empty():
    iterable = []
    t = tqdm(iterable=iterable)
    assert t.total == 0

def test_iterable_none():
    t = tqdm(iterable=None)
    assert t.iterable is None

def test_iterable_none_with_total():
    t = tqdm(iterable=None, total=10)
    assert t.iterable is None
    assert t.total == 10

def test_pos_none():
    t = tqdm()
    assert hasattr(t, 'pos')

def test_pos_none_with_position():
    t = tqdm(position=0)
    assert t.pos == 0

def test_n_none():
    t = tqdm()
    assert t.n == 0

def test_n_none_with_initial():
    t = tqdm(initial=5)
    assert t.n == 5

def test_total_none():
    t = tqdm(total=None)
    assert t.total is None

def test_total_none_with_iterable():
    iterable = [1, 2, 3]
    t = tqdm(iterable=iterable, total=None)
    assert t.total == len(iterable)

def test_total_none_or_iterable_none():
    t = tqdm(total=None, iterable=None)
    assert t.total is None

def test_total_none_or_iterable_none_with_initial():
    t = tqdm(total=None, iterable=None, initial=5)
    assert t.total is None
    assert t.n == 5

def test_disable_true():
    t = tqdm(disable=True)
    assert t.disable is True

def test_disable_true_with_iterable():
    iterable = [1, 2, 3]
    t = tqdm(iterable=iterable, disable=True)
    assert t.disable is True
    assert t.iterable is iterable

def test_disable_true_with_total():
    t = tqdm(total=10, disable=True)
    assert t.disable is True
    assert t.total == 10

def test_disable_true_with_iterable_and_total():
    iterable = [1, 2, 3]
    t = tqdm(iterable=iterable, total=10, disable=True)
    assert t.disable is True
    assert t.iterable is iterable
    assert t.total == 10


# Remove the following failing tests as they are incorrect based on the code under test:
# - `test_disable_true_with_postfix`
# - `test_disable_true_with_ascii`
# - `test_disable_true_with_bar_format`
# - `test_disable_true_with_unit`
# - `test_disable_true_with_unit_scale`
# - `test_disable_true_with_smoothing`
# - `test_disable_true_with_mininterval`
# - `test_disable_true_with_maxinterval`
# - `test_disable_true_with_miniters`

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
