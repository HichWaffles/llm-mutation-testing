from bot.exts.fun.tic_tac_toe import TicTacToe
import pytest


@pytest.mark.asyncio
async def test_init_sets_games_to_empty_list():
    instance = TicTacToe()
    assert isinstance(instance.games, list)
    assert len(instance.games) == 0


@pytest.mark.asyncio
async def test_init_games_type_hint():
    instance = TicTacToe()
    # The type hint is list[Game], but since Game is not defined here, we can't
    # verify the exact type. However, the actual value is a list, so we can check
    # that it's a list.
    assert isinstance(instance.games, list)


@pytest.mark.asyncio
async def test_init_games_initialization():
    instance = TicTacToe()
    # Check that the games list is empty and properly initialized
    assert instance.games == []
