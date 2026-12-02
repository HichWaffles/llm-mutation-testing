import pytest
from bot.exts.fun.tic_tac_toe import Game


@pytest.fixture
def game_with_board():
    # Create a mock Game instance with a specific board configuration
    class MockGame(Game):
        def __init__(self, players, ctx):
            self.board = {"a": "X", "b": "O", "c": " ", "d": "X", "e": "O", "f": " ", "g": "X", "h": "O", "i": " "}
    
    return MockGame(players=[], ctx=None)


def test_format_board_3x3_full(game_with_board):
    expected_line1 = f"{game_with_board.board['a']} {game_with_board.board['b']} {game_with_board.board['c']}"
    expected_line2 = f"{game_with_board.board['d']} {game_with_board.board['e']} {game_with_board.board['f']}"
    expected_line3 = f"{game_with_board.board['g']} {game_with_board.board['h']} {game_with_board.board['i']}"
    actual = game_with_board.format_board()
    assert "\n".join([expected_line1, expected_line2, expected_line3]) == actual

# M116: range(0, len(board), 4)
    # Wait this is not correct because the mutant changes the loop to use step=4 which may have different behavior.

# M170: line+2 replaced with line/2 (integer division). For example, if line is 0, it's 0, so accesses elements 0,1,0? Not sure but tests can check specific inputs.


# M114: step is not 3 but empty. In Python, range(a, b) without a step is same as step=1.
# Test with size 3 and step 1 would loop through all indices (0-2), leading to incorrect formatting.
