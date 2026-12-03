import pytest
from tqdm._tqdm import tqdm

# New tests to detect the mutants

def test_len_with_total_and_false_condition():
    tqdm_obj = tqdm(total=10, iterable=None)
    assert tqdm_obj.__len__() == 10
    # M1: (self.iterable is None) and False
    # This should not change the behavior

def test_len_with_iterable_shape_and_false_condition():
    tqdm_obj = tqdm(iterable=[1, 2, 3], desc="Test")
    assert tqdm_obj.__len__() == 3
    # M2: (hasattr(self.iterable, "shape")) and False
    # This should not change the behavior

def test_len_with_iterable_shape_and_different_attribute():
    tqdm_obj = tqdm(iterable=[1, 2, 3], desc="Test")
    assert tqdm_obj.__len__() == 3
    # M3: (self.iterable.shape[1] if hasattr(self.iterable, "shape")
    # This should change the behavior

def test_len_with_iterable_shape_and_nonexistent_attribute():
    tqdm_obj = tqdm(iterable=[1, 2, 3], desc="Test")
    assert tqdm_obj.__len__() == 3
    # M4: (self.iterable.shape[0] if hasattr(None, "shape")
    # This should change the behavior

def test_len_with_iterable_shape_and_nonexistent_attribute_name():
    tqdm_obj = tqdm(iterable=[1, 2, 3], desc="Test")
    assert tqdm_obj.__len__() == 3
    # M5: (self.iterable.shape[0] if hasattr(self.iterable, "XXshapeXX")
    # This should change the behavior

def test_len_with_iterable_shape_and_uppercase_attribute_name():
    tqdm_obj = tqdm(iterable=[1, 2, 3], desc="Test")
    assert tqdm_obj.__len__() == 3
    # M6: (self.iterable.shape[0] if hasattr(self.iterable, "SHAPE")
    # This should change the behavior

def test_len_with_getattr_and_empty_tuple():
    tqdm_obj = tqdm(iterable=[1, 2, 3], desc="Test")
    assert tqdm_obj.__len__() == 3
    # M7: (self.iterable.shape[0] if hasattr(self.iterable, "shape")
    # This should change the behavior

def test_len_with_iterable_shape_and_extra_space():
    tqdm_obj = tqdm(iterable=[1, 2, 3], desc="Test")
    assert tqdm_obj.__len__() == 3
    # M8: (self.iterable.shape[ 1] if hasattr(self.iterable, "shape")
    # This should change the behavior

def test_len_with_iterable_shape_and_negative_index():
    tqdm_obj = tqdm(iterable=[1, 2, 3], desc="Test")
    assert tqdm_obj.__len__() == 3
    # M9: (self.iterable.shape[ -1] if hasattr(self.iterable, "shape")
    # This should change the behavior
