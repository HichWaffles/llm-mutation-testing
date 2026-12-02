import pytest
from bot.exts.fun.tic_tac_toe import Game, check_win, Emojis
from unittest.mock import MagicMock, AsyncMock

@pytest.fixture
def mock_ctx():
    return MagicMock(channel=MagicMock(), message=MagicMock())

@pytest.fixture
def mock_player():
    return MagicMock(user=MagicMock(), ctx=MagicMock(), symbol="X")

@pytest.fixture
def mock_ai():
    return MagicMock(user=MagicMock(), symbol="O")

def test_game_init_draw_is_false():
    ctx = MagicMock()
    players = [MagicMock(), MagicMock()]
    game = Game(players, ctx)
    assert game.draw is False

def test_game_init_board_positions_1():
    ctx = MagicMock()
    players = [MagicMock(), MagicMock()]
    game = Game(players, ctx)
    assert game.board[1] == Emojis.number_emojis[1]

def test_game_init_board_positions_2():
    ctx = MagicMock()
    players = [MagicMock(), MagicMock()]
    game = Game(players, ctx)
    assert game.board[2] == Emojis.number_emojis[2]

def test_game_init_board_positions_3():
    ctx = MagicMock()
    players = [MagicMock(), MagicMock()]
    game = Game(players, ctx)
    assert game.board[3] == Emojis.number_emojis[3]

def test_game_init_board_positions_4():
    ctx = MagicMock()
    players = [MagicMock(), MagicMock()]
    game = Game(players, ctx)
    assert game.board[4] == Emojis.number_emojis[4]

def test_game_init_board_positions_5():
    ctx = MagicMock()
    players = [MagicMock(), MagicMock()]
    game = Game(players, ctx)
    assert game.board[5] == Emojis.number_emojis[5]

def test_game_init_board_positions_6():
    ctx = MagicMock()
    players = [MagicMock(), MagicMock()]
    game = Game(players, ctx)
    assert game.board[6] == Emojis.number_emojis[6]

def test_game_init_board_positions_7():
    ctx = MagicMock()
    players = [MagicMock(), MagicMock()]
    game = Game(players, ctx)
    assert game.board[7] == Emojis.number_emojis[7]

def test_game_init_board_positions_8():
    ctx = MagicMock()
    players = [MagicMock(), MagicMock()]
    game = Game(players, ctx)
    assert game.board[8] == Emojis.number_emojis[8]

def test_game_init_board_positions_9():
    ctx = MagicMock()
    players = [MagicMock(), MagicMock()]
    game = Game(players, ctx)
    assert game.board[9] == Emojis.number_emojis[9]

def test_game_init_players_players():
    players = [MagicMock(), MagicMock()]
    ctx = MagicMock()
    game = Game(players, ctx)
    assert game.players == players

def test_game_init_player_ai():
    players = [MagicMock(), MagicMock()]
    ctx = MagicMock()
    game = Game(players, ctx)
    assert game.players[0] is players[0]
    assert game.players[1] is players[1]

def test_game_init_ai_ai():
    players = [MagicMock(), MagicMock()]
    ctx = MagicMock()
    game = Game(players, ctx)
    assert game.players[0] is players[0]
    assert game.players[1] is players[1]

def test_game_init_one_player():
    players = [MagicMock()]
    ctx = MagicMock()
    with pytest.raises(IndexError):
        Game(players, ctx)

def test_game_init_current_player():
    players = [MagicMock(), MagicMock()]
    ctx = MagicMock()
    game = Game(players, ctx)
    assert game.current == players[0]

def test_game_init_next_player():
    players = [MagicMock(), MagicMock()]
    ctx = MagicMock()
    game = Game(players, ctx)
    assert game.next == players[1]

def test_game_init_winner_is_none():
    ctx = MagicMock()
    players = [MagicMock(), MagicMock()]
    game = Game(players, ctx)
    assert game.winner is None
