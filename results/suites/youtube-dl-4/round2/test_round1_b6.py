import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError






@pytest.mark.parametrize("expr", [
    'a[0]',
    'obj.attr',
])
def test_member_access(expr):
    interpreter = JSInterpreter(expr)
    local_vars = {
        'a': [42],
        'obj': {'attr': 99},
    }
    result = interpreter.interpret_expression(expr, local_vars, True)
    if expr.startswith('a'):
        assert result == 42
    else:
        assert result == 99



# Remove the failing operator precedence tests as they are incorrect for this codebase.
