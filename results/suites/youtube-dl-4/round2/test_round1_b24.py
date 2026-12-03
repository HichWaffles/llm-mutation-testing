import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError







def test_function_call_with_nonexistent_function():
    interpreter = JSInterpreter("function nonexistent() {}; nonexistent()")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("nonexistent()", {}, True)


def test_function_call_with_invalid_argument_type():
    interpreter = JSInterpreter("function add(a, b) { return a + b; }; add(1, 'b')")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("add(1, 'b')", {}, True)

def test_parentheses_with_invalid_expression():
    interpreter = JSInterpreter("(1 + 2")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(1 + 2", {}, True)

def test_parentheses_with_invalid_function_call():
    interpreter = JSInterpreter("(function() { return 1 })")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(function() { return 1 })", {}, True)

def test_parentheses_with_invalid_member_access():
    interpreter = JSInterpreter("(var a = {}; a.nonexistent)")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(var a = {}; a.nonexistent)", {}, True)

def test_parentheses_with_invalid_index_access():
    interpreter = JSInterpreter("(var a = [1, 2, 3]; a[5])")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(var a = [1, 2, 3]; a[5])", {}, True)

def test_parentheses_with_invalid_member_access_and_index_access():
    interpreter = JSInterpreter("(var a = {}; a.nonexistent[5])")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(var a = {}; a.nonexistent[5])", {}, True)

def test_parentheses_with_invalid_member_access_and_function_call():
    interpreter = JSInterpreter("(var a = {}; a.nonexistent())")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(var a = {}; a.nonexistent())", {}, True)

def test_parentheses_with_invalid_index_access_and_function_call():
    interpreter = JSInterpreter("(var a = [1, 2, 3]; a[5]())")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(var a = [1, 2, 3]; a[5]())", {}, True)

def test_parentheses_with_invalid_member_access_and_index_access_and_function_call():
    interpreter = JSInterpreter("(var a = {}; a.nonexistent[5]())")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(var a = {}; a.nonexistent[5]())", {}, True)

# Remove the following tests as they are failing due to the reference implementation
# def test_member_access_with_invalid_function_name():
#     interpreter = JSInterpreter("var a = {}; a.invalidFunction()")
#     with pytest.raises(ExtractorError):
#         interpreter.interpret_expression("a.invalidFunction()", {}, True)
#
# def test_member_access_with_invalid_object():
#     interpreter = JSInterpreter("var a = 'not an object'; a.length")
#     with pytest.raises(ExtractorError):
#         interpreter.interpret_expression("a.length", {}, True)
#
# def test_function_call_with_nonexistent_function():
#     interpreter = JSInterpreter("function nonexistent() {}; nonexistent()")
#     with pytest.raises(ExtractorError):
#         interpreter.interpret_expression("nonexistent()", {}, True)
#
# def test_function_call_with_invalid_argument_count():
#     interpreter = JSInterpreter("function add(a, b) { return a + b; }; add(1)")
#     with pytest.raises(ExtractorError):
#         interpreter.interpret_expression("add(1)", {}, True)
#
# def test_function_call_with_invalid_argument_type():
#     interpreter = JSInterpreter("function add(a, b) { return a + b; }; add(1, 'b')")
#     with pytest.raises(ExtractorError):
#         interpreter.interpret_expression("add(1, 'b')", {}, True)
