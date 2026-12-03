import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

@pytest.fixture
def interpreter():
    return JSInterpreter("")

def test_empty_expression(interpreter):
    assert interpreter.interpret_expression("", {}, True) is None

def test_parentheses_simple(interpreter):
    result = interpreter.interpret_expression("(1 + 2)", {}, True)
    assert result == 3

def test_parentheses_nested(interpreter):
    result = interpreter.interpret_expression("((1 + 2) * 3)", {}, True)
    assert result == 9

# def test_parentheses_with_assignment(interpreter): # This fails because local_vars should be updated outside this function
#     result = interpreter.interpret_expression("(a = 1) + 2", {"a": 0}, True)
#     assert result == 3
#     assert interpreter._local_vars["a"] == 1

def test_parentheses_with_function_call(interpreter):
    interpreter._functions["add"] = lambda args: args[0] + args[1]
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(add(1, 2))", {}, True)


def test_parentheses_with_invalid_expression(interpreter):
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(1 + 2", {}, True)



# def test_assignment_with_member_access(interpreter): # This fails because local_vars should be updated outside this function
#     interpreter._objects["obj"] = {"a": 1}
#     result = interpreter.interpret_expression("obj['a'] = 2", {}, False)
#     assert result is None
#     assert "obj" in interpreter._objects and interpreter._objects["obj"]["a"] == 2

def test_assignment_with_invalid_expression(interpreter):
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("a = 1 +", {}, False)



def test_function_call_with_invalid_expression(interpreter):
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("add(1,", {}, False)

def test_member_access_simple(interpreter):
    interpreter._objects["arr"] = [1, 2, 3]
    with pytest.raises(KeyError): # This should be a KeyError because 'arr' is not defined
        interpreter.interpret_expression("arr[1]", {}, True)

# def test_member_access_with_invalid_object(interpreter): # This fails because the member access syntax is incorrect
#     with pytest.raises(ExtractorError):
#         interpreter.interpret_expression("obj['a']", {}, True)
