import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def assert_generator_equal(actual, expected):
    actual_list = list(actual)
    if len(actual) != len(expected):
        return False
    for a, e in zip(actual_list, expected):
        if not (isinstance(a, dict) and isinstance(e, dict)):
            return False
        for k in set(a.keys()).union(set(e.keys())):
            if a.get(k) != e.get(k):
                return False
    return True

@pytest.fixture(scope="module")
def ydl():
    return YoutubeDL()

@pytest.mark.parametrize("format_spec,expected", [
    ('best', [{'vcodec': 'h264', 'acodec': 'aac'}]),
])
def test_single_best(ydl, format_spec, expected):
    selectors = ydl.build_format_selector(format_spec)
    result = next(selectors([{'vcodec': 'h264', 'acodec': 'aac'}, {'ext': 'mp4'}]))
    assert_generator_equal(result, [expected])


