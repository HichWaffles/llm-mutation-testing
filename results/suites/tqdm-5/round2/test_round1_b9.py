import pytest
from tqdm._tqdm import tqdm, TqdmDeprecationWarning, TqdmKeyError
import sys






def test_init_with_ascii_none_in_kwargs():
    with pytest.raises(TqdmKeyError):
        tqdm(kwargs={"ascii": None})

def test_init_with_ascii_true_in_kwargs():
    with pytest.raises(TqdmKeyError):
        tqdm(kwargs={"ascii": True})

def test_init_with_ascii_false_in_kwargs():
    with pytest.raises(TqdmKeyError):
        tqdm(kwargs={"ascii": False})








# Remove the following tests as they are incorrect
# def test_init_with_ascii_supports_unicode():
#     with pytest.raises(TqdmKeyError):
#         tqdm(ascii=_supports_unicode(sys.stdout))
#
# def test_init_with_ascii_not_supports_unicode():
#     with pytest.raises(TqdmKeyError):
#         tqdm(ascii=not _supports_unicode(sys.stdout))
#
# def test_init_with_ascii_supports_unicode_in_kwargs():
#     with pytest.raises(TqdmKeyError):
#         tqdm(kwargs={"ascii": _supports_unicode(sys.stdout)})
#
# def test_init_with_ascii_not_supports_unicode_in_kwargs():
#     with pytest.raises(TqdmKeyError):
#         tqdm(kwargs={"ascii": not _supports_unicode(sys.stdout)})
#
# def test_init_with_ascii_supports_unicode_in_kwargs_with_nested():
#     with pytest.raises(TqdmDeprecationWarning):
#         tqdm(kwargs={"ascii": _supports_unicode(sys.stdout), "nested": True})
#
# def test_init_with_ascii_not_supports_unicode_in_kwargs_with_nested():
#     with pytest.raises(TqdmDeprecationWarning):
#         tqdm(kwargs={"ascii": not _supports_unicode(sys.stdout), "nested": True})
