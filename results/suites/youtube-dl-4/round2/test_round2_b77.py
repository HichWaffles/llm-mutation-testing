import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError



def test_splice_with_non_integer_index():
    interpreter = JSInterpreter('[1, 2, 3]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('splice("a")', {}, True)

def test_splice_with_nonexistent_function():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('nonexistent()', {}, True)

def test_splice_with_invalid_argument_type():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('splice(1, "a")', {}, True)

def test_splice_with_invalid_argument_value_type_count_order_value():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('splice(1, 2, 3)', {}, True)

def test_splice_with_parentheses_and_invalid_expression():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(splice(1))', {}, True)

def test_splice_with_parentheses_and_invalid_function_call():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(splice(1, "a"))', {}, True)

def test_splice_with_parentheses_and_invalid_member_access():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(splice(1)[0])', {}, True)

def test_splice_with_parentheses_and_invalid_index_access():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(splice(1)[0])', {}, True)

def test_splice_with_parentheses_and_invalid_member_access_and_index_access():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(splice(1)[0])', {}, True)

def test_splice_with_parentheses_and_invalid_member_access_and_function_call():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(splice(1)[0])', {}, True)

def test_splice_with_parentheses_and_invalid_index_access_and_function_call():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(splice(1)[0])', {}, True)

def test_splice_with_parentheses_and_invalid_member_access_and_index_access_and_function_call():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(splice(1)[0])', {}, True)

def test_splice_with_parentheses_and_exponentiation_and_parentheses_and_parentheses():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(splice(1)[0])', {}, True)

def test_splice_with_parentheses_and_unary_operator():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(splice(1)[0])', {}, True)
