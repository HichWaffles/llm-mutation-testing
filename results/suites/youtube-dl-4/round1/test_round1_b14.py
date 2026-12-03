import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


def test_splice_with_negative_howMany():
    interpreter = JSInterpreter('[]')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('splice(0, -1)', local_vars, allow_recursion=1)


def test_splice_with_non_integer_howMany():
    interpreter = JSInterpreter('[]')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('splice(0, "a")', local_vars, allow_recursion=1)


def test_splice_with_non_integer_index():
    interpreter = JSInterpreter('[]')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('splice("a", 1)', local_vars, allow_recursion=1)


@pytest.mark.parametrize(
    'expr',
    [
        (' splice(),'),
        (" splice('',),"),
        (' splice("", ""),'),
    ],
)
def test_splice_with_empty_args(expr):
    interpreter = JSInterpreter('')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression(expr.strip(), local_vars, allow_recursion=1)








def test_member_access_with_non_string_method():
    interpreter = JSInterpreter('{ a: 1 }')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('a[1]()', local_vars, allow_recursion=1)


@pytest.mark.parametrize(
    'expr',
    [
        ('{}["b"]'),
        ("{'c': {}}['d']"),
        ("{e:[], f:{}, g:'h'}['i']"),
        ("[]['j']")
    ],
)
def test_member_access_with_nonexistent_object(expr):
    interpreter = JSInterpreter('')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression(expr.strip(), local_vars, allow_recursion=1)


def test_member_access_with_non_existent_object_method():
    interpreter = JSInterpreter('{}')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("{}.nonexistent_method()", local_vars, allow_recursion=1)




def test_member_access_with_non_string_object_method():
    interpreter = JSInterpreter('{ a: [] }')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('a[1]()', local_vars, allow_recursion=1)
