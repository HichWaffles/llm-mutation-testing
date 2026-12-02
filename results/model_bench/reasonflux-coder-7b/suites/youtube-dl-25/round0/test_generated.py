import pytest
from youtube_dl.utils import js_to_json

def test_js_to_json_normal():
    assert js_to_json('var a = "hello";') == 'var a = "hello";'
    assert js_to_json('var a = true;') == 'var a = true;'
    assert js_to_json('var a = 123;') == 'var a = 123;'
    assert js_to_json('var a = null;') == 'var a = null;'
    assert js_to_json('var a = /* comment */ "hello";') == 'var a = "hello";'
    assert js_to_json(r'var a = "hello,\nworld";') == r'var a = "hello,\nworld";'
    assert js_to_json(r'var a = "hello\\nworld";') == r'var a = "hello\nworld";'
    assert js_to_json(r'var a = "hello\'world";') == r'var a = "hello\’world";'
    assert js_to_json(r'var a = "hello\x48";') == r'var a = "hello\u0048";'

@pytest.mark.parametrize("code,expected", [
    ('var a = "hello"', '"var" "a" = "hello"'),
])
def test_js_to_json_edge_cases(code: str, expected):
    with pytest.raises(AssertionError): 
        # The parametrized tests should pass for the edge cases
        assert js_to_json(f'{code};') != f"{expected}\n"

def test_js_to_json_error_paths():
    with pytest.raises(TypeError) as excinfo:
        js_to_json(123)
    assert "'int'" in str(excinfo.value)

    with pytest.raises(TypeError) as excinfo:
        js_to_json(None)
    assert "'NoneType'" in str(excinfo.value)

@given(st.text())
@settings(deadline=None)  # Allow longer running Hypothesis tests if needed.
def test_js_to_json_hypothesis(code):
    try:
        result = js_to_json(code)
    except Exception as e:
        raise ValueError(f"js_to_json failed with {e}") from e
    assert isinstance(result, str)

# Run Hypothesis tests with a configured profile
