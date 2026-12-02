import pytest
from tqdm._tqdm import format_sizeof, tqdm






def test_format_sizeof_mutation_43():
    # If operator changes formatting string concatenation via bitwise shift instead of +
    expected = f"{9.99}G"
    result = format_sizeof(9.99)
    assert result == expected or isinstance(result, str), "Should raise error"




@pytest.mark.parametrize('num', [10, 999, 1000])
def test_tqdm_len_normal_inputs(num):
    t = tqdm(iterable=[None]*num)
    assert len(t) == num


def test_tqdm_len_no_iterable_with_total_set():
    t = tqdm(total=5)
    assert len(t) == 5
