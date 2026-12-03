import pytest
from tqdm._tqdm import tqdm, TqdmDeprecationWarning, TqdmKeyError
import sys

def test_init_with_nested_keyword():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(nested=True)

def test_init_with_nested_keyword_or_true():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(nested=True or True)

def test_init_with_nested_keyword_none():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(nested=None)

def test_init_with_nested_keyword_false():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(nested=False)

def test_init_with_nested_keyword_empty_string():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(nested="")

def test_init_with_nested_keyword_non_string():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(nested=123)

def test_init_with_nested_keyword_non_boolean():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(nested=1.0)

def test_init_with_nested_keyword_non_iterable():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(nested=[])

def test_init_with_nested_keyword_non_dict():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(nested={})

def test_init_with_nested_keyword_non_set():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(nested=set())

def test_init_with_nested_keyword_non_tuple():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(nested=())

def test_init_with_nested_keyword_non_function():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(nested=lambda: None)

def test_init_with_nested_keyword_non_class():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(nested=object)

def test_init_with_nested_keyword_non_module():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(nested=pytest)

def test_init_with_nested_keyword_non_builtin():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(nested=max)

def test_init_with_nested_keyword_non_special_method():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(nested=tqdm.__init__)

def test_init_with_nested_keyword_non_special_attribute():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(nested=tqdm.__name__)

def test_init_with_nested_keyword_non_special_function():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(nested=tqdm.__doc__)

def test_init_with_nested_keyword_non_special_class():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(nested=tqdm.__module__)

def test_init_with_nested_keyword_non_special_module():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(nested=tqdm.__class__)

def test_init_with_nested_keyword_non_special_builtin():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(nested=tqdm.__new__)

def test_init_with_nested_keyword_non_special_special_method():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(nested=tqdm.__init__.__init__)

def test_init_with_nested_keyword_non_special_special_attribute():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(nested=tqdm.__init__.__name__)
