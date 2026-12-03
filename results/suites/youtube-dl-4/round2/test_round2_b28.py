import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


def test_empty_expression():
    interpreter = JSInterpreter('')
    result = interpreter.interpret_expression('', {}, True)
    assert result is None




@pytest.mark.parametrize("var_name,value", [
    ("x", "4"),
    ("y", "-7")
])
def test_variable_assignment(var_name, value):
    expr = f"{var_name}={value}"
    local_vars = {}
    interpreter = JSInterpreter(f"global {var_name}")
    interpreter.interpret_statement(expr, local_vars, True)
    assert local_vars[var_name] == int(value)


def test_simple_addition():
    interpreter = JSInterpreter('a + b')
    local_vars = {'a': 3, 'b': 5}
    result = interpreter.interpret_expression('a + b', local_vars, True)
    assert result == 8



# Remove or fix failing tests that do not conform to the reference implementation's behavior.
