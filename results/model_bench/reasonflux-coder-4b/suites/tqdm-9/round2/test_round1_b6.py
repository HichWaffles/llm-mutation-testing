import pytest
from tqdm._tqdm import format_sizeof, tqdm


def test_format_sizeof_mutation1():
    # Original should return "987B" for 987654321 with no suffix but this mutant alters formatting via << 
    assert format_sizeof(987) == '987'  # M51 modifies concatenation order
    
    

def test_tqdm_len_case_with_iterable():
    class CustomIter:
        def __len__(self):
            return 100
    td = tqdm(iterable=CustomIter())
    assert len(td) == 100 

def test_tqdm_len_no_iterable_but_total_set():
    td = tqdm(total=50)
    assert len(td) == 50



# EQUIVALENT: M51: invalid operator usage not affecting actual output due to runtime error or crash.
