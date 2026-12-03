import pytest
from tqdm._tqdm import tqdm, TqdmDeprecationWarning, TqdmKeyError
import sys


def test_init_without_arguments():
    assert isinstance(tqdm(), tqdm)


    



@ pytest.fixture(params=[None, {}, {'invalid': None}, ['invalid'], ('invalid',)])
def invalid_dynamic_ncols(request):
    return request.param


