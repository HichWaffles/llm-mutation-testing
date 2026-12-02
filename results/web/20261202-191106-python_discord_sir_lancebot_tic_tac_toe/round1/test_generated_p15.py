import pytest

class Game:
    pass

class TicTacToe:
    def __init__(self):
        self.games: list[Game] = []

def test_init_sets_games_to_empty_list():
    instance = TicTacToe()
    assert isinstance(instance.games, list)
    assert len(instance.games) == 0

def test_init_games_type_hint_is_correct():
    instance = TicTacToe()
    assert isinstance(instance.games, list)
    assert all(isinstance(game, Game) for game in instance.games)

def test_init_games_is_empty_list():
    instance = TicTacToe()
    assert instance.games == []
