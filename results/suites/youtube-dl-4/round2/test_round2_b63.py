import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


def test_member_access_with_valid_function_name():
    interpreter = JSInterpreter('obj.split("")')
    result = interpreter.interpret_expression('obj.split("")', {'obj': 'abc'}, True)
    assert result == ['a', 'b', 'c']



def test_member_access_with_valid_member():
    interpreter = JSInterpreter('obj.length')
    result = interpreter.interpret_expression('obj.length', {'obj': 'abc'}, True)
    assert result == 3

def test_member_access_with_valid_member_and_index():
    interpreter = JSInterpreter('obj[0]')
    result = interpreter.interpret_expression('obj[0]', {'obj': 'abc'}, True)
    assert result == 'a'


def test_member_access_with_valid_member_and_negative_index():
    interpreter = JSInterpreter('obj[-1]')
    result = interpreter.interpret_expression('obj[-1]', {'obj': 'abc'}, True)
    assert result == 'c'


def test_member_access_with_valid_member_and_single_char():
    interpreter = JSInterpreter('obj.split("")')
    result = interpreter.interpret_expression('obj.split("")', {'obj': 'a'}, True)
    assert result == ['a']

def test_member_access_with_valid_member_and_multiple_chars():
    interpreter = JSInterpreter('obj.split("")')
    result = interpreter.interpret_expression('obj.split("")', {'obj': 'abc'}, True)
    assert result == ['a', 'b', 'c']




def test_member_access_with_valid_member_and_empty_string_list():
    interpreter = JSInterpreter('obj.join("")')
    result = interpreter.interpret_expression('obj.join("")', {'obj': ['a', 'b', 'c']}, True)
    assert result == 'abc'

def test_member_access_with_valid_member_and_non_empty_string_list():
    interpreter = JSInterpreter('obj.join("-")')
    result = interpreter.interpret_expression('obj.join("-")', {'obj': ['a', 'b', 'c']}, True)
    assert result == 'a-b-c'




