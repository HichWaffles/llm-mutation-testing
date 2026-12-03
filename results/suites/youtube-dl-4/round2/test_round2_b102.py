import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_splice_with_negative_index():
    interpreter = JSInterpreter("[]")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("splice(-1, 1)", local_vars, allow_recursion=True)

def test_splice_with_large_index():
    interpreter = JSInterpreter("[]")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("splice(1000, 1)", local_vars, allow_recursion=True)

def test_splice_with_non_integer_index():
    interpreter = JSInterpreter("[]")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("splice('a', 1)", local_vars, allow_recursion=True)

def test_splice_with_non_integer_howMany():
    interpreter = JSInterpreter("[]")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("splice(0, 'a')", local_vars, allow_recursion=True)

def test_splice_with_negative_howMany():
    interpreter = JSInterpreter("[]")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("splice(0, -1)", local_vars, allow_recursion=True)

def test_splice_with_large_howMany():
    interpreter = JSInterpreter("[]")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("splice(0, 1000)", local_vars, allow_recursion=True)

def test_splice_with_non_list_object():
    interpreter = JSInterpreter("123")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("splice(0, 1)", local_vars, allow_recursion=True)

def test_splice_with_non_list_object_method():
    interpreter = JSInterpreter("123")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("123.splice(0, 1)", local_vars, allow_recursion=True)

def test_splice_with_non_list_object_method_and_index():
    interpreter = JSInterpreter("123")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("123.splice('a', 1)", local_vars, allow_recursion=True)

def test_splice_with_non_list_object_method_and_non_integer_index():
    interpreter = JSInterpreter("123")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("123.splice('a', 'b')", local_vars, allow_recursion=True)

def test_splice_with_non_list_object_method_and_negative_index():
    interpreter = JSInterpreter("123")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("123.splice(-1, 1)", local_vars, allow_recursion=True)

def test_splice_with_non_list_object_method_and_large_index():
    interpreter = JSInterpreter("123")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("123.splice(1000, 1)", local_vars, allow_recursion=True)

def test_splice_with_non_list_object_method_and_non_integer_howMany():
    interpreter = JSInterpreter("123")
    local_vars = {}
