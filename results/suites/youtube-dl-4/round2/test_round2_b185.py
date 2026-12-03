import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


def test_function_call_with_one_argument_mutant_M109():
    interpreter = JSInterpreter('''
        function add(a, b) {
            return a + b;
        }
    ''')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('add(1, 2)', {}, True)




def test_function_call_with_mixed_arguments_mutant_M109():
    interpreter = JSInterpreter('''
        function add(a, b) {
            return a + b;
        }
    ''')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('add(1, "2")', {}, True)



def test_function_call_with_invalid_argument():
    interpreter = JSInterpreter('''
        function add(a, b) {
            return a + b;
        }
    ''')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('add(1, "two")', {}, True)

def test_function_call_with_invalid_argument_mutant_M109():
    interpreter = JSInterpreter('''
        function add(a, b) {
            return a + b;
        }
    ''')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('add(1, "two")', {}, True)

