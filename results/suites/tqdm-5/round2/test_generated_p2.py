import pytest
from tqdm._tqdm import tqdm
import sys
import time

# Mocking sys.stderr for testing
class MockFile:
    def __init__(self):
        self.write_calls = []
        self.isatty = False

    def write(self, text):
        self.write_calls.append(text)

    def flush(self):
        pass

@pytest.fixture
def mock_stderr():
    return MockFile()


def test_init_with_disable_true(mock_stderr):
    tqdm(iterable=range(10), disable=True, file=mock_stderr)
    assert mock_stderr.write_calls == []











def test_init_with_gui_true(mock_stderr):
    tqdm(iterable=range(10), gui=True, file=mock_stderr)
    assert mock_stderr.write_calls == []








