import pytest
from tqdm._tqdm import tqdm, TqdmDeprecationWarning, TqdmKeyError
import sys

@pytest.fixture
def mock_tqdm():
    class MockTqdm(tqdm):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self.mock_calls = []

        def __iter__(self):
            for item in super().__iter__():
                self.mock_calls.append(item)
                yield item

    return MockTqdm


def test_init_with_iterable(mock_tqdm):
    mock_tqdm_instance = mock_tqdm(iterable=[1, 2, 3])
    assert mock_tqdm_instance.total == 3
    assert mock_tqdm_instance.n == 0

def test_init_with_total(mock_tqdm):
    mock_tqdm_instance = mock_tqdm(total=10)
    assert mock_tqdm_instance.total == 10
    assert mock_tqdm_instance.n == 0

def test_init_with_leave_false(mock_tqdm):
    mock_tqdm_instance = mock_tqdm(iterable=[1, 2, 3], leave=False)
    assert mock_tqdm_instance.leave is False


def test_init_with_ncols(mock_tqdm):
    mock_tqdm_instance = mock_tqdm(ncols=80)
    assert mock_tqdm_instance.ncols == 80

def test_init_with_mininterval(mock_tqdm):
    mock_tqdm_instance = mock_tqdm(mininterval=0.5)
    assert mock_tqdm_instance.mininterval == 0.5

def test_init_with_maxinterval(mock_tqdm):
    mock_tqdm_instance = mock_tqdm(maxinterval=2.0)
    assert mock_tqdm_instance.maxinterval == 2.0

def test_init_with_miniters(mock_tqdm):
    mock_tqdm_instance = mock_tqdm(miniters=10)
    assert mock_tqdm_instance.miniters == 10

def test_init_with_ascii(mock_tqdm):
    mock_tqdm_instance = mock_tqdm(ascii=True)
    assert mock_tqdm_instance.ascii is True

def test_init_with_disable(mock_tqdm):
    mock_tqdm_instance = mock_tqdm(disable=True)
    assert mock_tqdm_instance.disable is True

def test_init_with_unit(mock_tqdm):
    mock_tqdm_instance = mock_tqdm(unit='it')
    assert mock_tqdm_instance.unit == 'it'

def test_init_with_unit_scale(mock_tqdm):
    mock_tqdm_instance = mock_tqdm(unit_scale=True)
    assert mock_tqdm_instance.unit_scale is True


@pytest.mark.parametrize("bar_format", ['{l_bar}{bar}{r_bar}'])
def test_init_with_bar_format(bar_format, mock_tqdm):
    mock_tqdm_instance = mock_tqdm(bar_format=bar_format)
    assert mock_tqdm_instance.bar_format == bar_format




def test_init_with_unit_divisor(mock_tqdm):
    mock_tqdm_instance = mock_tqdm(unit_divisor=100)
    assert mock_tqdm_instance.unit_divisor == 100
