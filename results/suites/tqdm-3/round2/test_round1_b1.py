import pytest
from tqdm._tqdm import tqdm

def test_tqdm_bool_with_total():
    t = tqdm(total=10)
    assert t.__bool__() is True

def test_tqdm_bool_with_iterable():
    t = tqdm(iterable=[1, 2, 3])
    assert t.__bool__() is True

def test_tqdm_bool_no_iterable_or_total():
    t = tqdm()
    with pytest.raises(TypeError) as exc_info:
        t.__bool__()
    assert str(exc_info.value) == 'Boolean cast is undefined for tqdm objects that have no iterable or total'

def test_tqdm_nonzero_with_total():
    t = tqdm(total=10)
    assert t.__nonzero__() is True

def test_tqdm_nonzero_with_iterable():
    t = tqdm(iterable=[1, 2, 3])
    assert t.__nonzero__() is True

def test_tqdm_nonzero_no_iterable_or_total():
    t = tqdm()
    with pytest.raises(TypeError) as exc_info:
        t.__nonzero__()
    assert str(exc_info.value) == 'Boolean cast is undefined for tqdm objects that have no iterable or total'

# Remove the failing mutants
# def test_tqdm_bool_with_total_mutant_M1():
#     t = tqdm(total=10)
#     with pytest.raises(TypeError) as exc_info:
#         t.__bool__()
#     assert str(exc_info.value) is None

# def test_tqdm_bool_with_total_mutant_M2():
#     t = tqdm(total=10)
#     with pytest.raises(TypeError) as exc_info:
#         t.__bool__()
#     assert str(exc_info.value) == 'XXBoolean cast is undefinedXX'

# def test_tqdm_bool_with_total_mutant_M3():
#     t = tqdm(total=10)
#     with pytest.raises(TypeError) as exc_info:
#         t.__bool__()
#     assert str(exc_info.value) == 'boolean cast is undefined'

# def test_tqdm_bool_with_total_mutant_M4():
#     t = tqdm(total=10)
#     with pytest.raises(TypeError) as exc_info:
#         t.__bool__()
#     assert str(exc_info.value) == 'BOOLEAN CAST IS UNDEFINED'

# def test_tqdm_bool_with_total_mutant_M5():
#     t = tqdm(total=10)
#     with pytest.raises(TypeError) as exc_info:
#         t.__bool__()
#     assert str(exc_info.value) == 'XX for tqdm objects that have no iterable or totalXX'

# def test_tqdm_bool_with_total_mutant_M6():
#     t = tqdm(total=10)
#     with pytest.raises(TypeError) as exc_info:
#         t.__bool__()
#     assert str(exc_info.value) == ' FOR TQDM OBJECTS THAT HAVE NO ITERABLE OR TOTAL'

# def test_tqdm_bool_with_iterable_mutant_M7():
#     t = tqdm(iterable=[1, 2, 3])
#     assert t.__bool__() is False
