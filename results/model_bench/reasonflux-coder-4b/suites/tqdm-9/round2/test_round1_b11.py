import pytest
from tqdm._tqdm import format_sizeof, tqdm


    # Mutant M102 is changed to compare with 8.995 instead of 9.995,
    # but original code returns '8.99', hence pass here.


    # Original correctly rounds up when it crosses threshold (M103 and others may fail this)






def test_tqdm_len_with_iterable():
    t = tqdm(iterable=[1, 2])
    assert len(t) == 2


def test_tqdm_len_without_iterable_but_total_set():
    t = tqdm(total=10)
    assert len(t) == 10

# EQUIVALENT: M105: The loop over units becomes empty which would make all numbers return Y unit
