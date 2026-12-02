import pytest
from unittest.mock import AsyncMock, MagicMock
from bot.exts.fun.tic_tac_toe import TicTacToe

@pytest.mark.asyncio
async def test_m358_draw_players():
    class MockTicTacToe(TicTacToe):
        async def tic_tac_toe_logs(self, ctx: MagicMock) -> None:
            if len(self.games) < 1:
                await ctx.send("No recent games.")
                return
            log_games = []
            for i, game in enumerate(self.games):
                if game.over and not game.canceled:
                    if game.draw:
                        log_games.append(
                            f"**#{i+1}**: {game.players[0]} vs {game.players[1]} (draw)"
                        )
