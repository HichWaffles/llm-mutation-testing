import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

# Test for mutant M252: len(argvals) > 1 instead of len(argvals) == 1
def test_mutant_M252():
    interpreter = JSInterpreter("['a', 'b'].slice(1)")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("['a', 'b'].slice(1)", {}, True)

# Test for mutant M253: member > 'reverse' instead of member == 'reverse'
def test_mutant_M253():
    interpreter = JSInterpreter("['a', 'b'].reverse()")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("['a', 'b'].reverse()", {}, True)

# Test for mutant M254: len(argvals) > 0 instead of len(argvals) == 0
def test_mutant_M254():
    interpreter = JSInterpreter("['a', 'b'].splice(0, 1)")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("['a', 'b'].splice(0, 1)", {}, True)

# Test for mutant M255: member > 'slice' instead of member == 'slice'
def test_mutant_M255():
    interpreter = JSInterpreter("['a', 'b'].slice(1)")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("['a', 'b'].slice(1)", {}, True)

# Test for mutant M256: member > 'splice' instead of member == 'splice'
def test_mutant_M256():
    interpreter = JSInterpreter("['a', 'b'].splice(0, 1)")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("['a', 'b'].splice(0, 1)", {}, True)

# Test for mutant M257: member >= 'length' instead of member == 'length'
def test_mutant_M257():
    interpreter = JSInterpreter("['a', 'b'].length")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("['a', 'b'].length", {}, True)

# Test for mutant M258: arg_str >= '' instead of arg_str == ''
def test_mutant_M258():
    interpreter = JSInterpreter("['a', 'b'].join('')()")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("['a', 'b'].join('')()", {}, True)

# Test for mutant M259: member >= 'split' instead of member == 'split'
def test_mutant_M259():
    interpreter = JSInterpreter("['a', 'b'].split()")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("['a', 'b'].split()", {}, True)

# Test for mutant M260: argvals >= ('',) instead of argvals == ('',)
def test_mutant_M260():
    interpreter = JSInterpreter("['a', 'b'].split()")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("['a', 'b'].split()", {}, True)

# Test for mutant M261: member >= 'join' instead of member == 'join'
def test_mutant_M261():
    interpreter = JSInterpreter("['a', 'b'].join('')()")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("['a', 'b'].join('')()", {}, True)
