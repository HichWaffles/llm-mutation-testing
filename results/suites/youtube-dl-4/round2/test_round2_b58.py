import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


def test_empty_expression():
    interpreter = JSInterpreter('')
    assert interpreter.interpret_expression('', {}, True) is None


@pytest.mark.parametrize("expr", [
    "(()",
    "(())()",
])
def test_parentheses_with_missing_closing_bracket(expr):
    interpreter = JSInterpreter('code')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression(expr, {}, True)





    

        
@pytest.mark.parametrize("index_value", [None, [], set(), dict()])
def test_member_and_index_accesses(index_value):
    for member in ('method', 42, None, '', '[].length'):
        expression = f'obj.{member}()[{str(index_value)}]'
        interpreter = JSInterpreter(expression)
        with pytest.raises(ExtractorError):
            interpreter.interpret_expression(expression,
                                          {"obj": "value"}, True)




