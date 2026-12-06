import pytest
from unittest.mock import AsyncMock, MagicMock
from bot.exts.fun.tic_tac_toe import TicTacToe




@pytest.mark.asyncio
async def test_show_tic_tac_toe_board_valid_game_draw_case():
    # Arrange
    class Game:
        def __init__(self):
            self.players = ["Player X", "Player O"]
            self.draw = True
            self.format_board = lambda: "X|O|X\n---\nO|X|O\n---\nX|O|X"
        
        def __getitem__(self, index):
            return self.players[index]
    
    cog = TicTacToe()
    cog.games = [Game()]
    
    mock_ctx = MagicMock()
    mock_ctx.send = AsyncMock()
    
    # Act
