import pytest
from unittest.mock import AsyncMock, MagicMock, Mock
from discord.ext.commands.context import Context
from discord.message import Message
from discord.reaction import Reaction
from discord.user import User
import asyncio
import time

# Assuming Emojis.confirmation and Emojis.decline are defined somewhere (e.g., constants)
Emojis = type('Emojis', (), {'confirmation': '✅', 'decline': '❌'})
CONFIRMATION_MESSAGE = "test msg"

class Player:
    def __init__(self, user):
        self.user = user

class AI(Player):
    pass

class Game:
    def __init__(self, players: list[Player | AI], ctx: Context):
        self.players = players
        self.ctx = ctx
        self.over = False
        self.canceled = False

    async def get_confirmation(self) -> tuple[bool, str | None]:
        """
        Ask does user want to play TicTacToe against requester. First player is always requester.

        This return tuple that have:
        - first element boolean (is game accepted?)
        - (optional, only when first element is False, otherwise None) reason for declining.
        """
        confirm_message = await self.ctx.send(
            CONFIRMATION_MESSAGE.format(
                opponent=self.players[1].user.mention,
                requester=self.players[0].user.mention
            )
        )
        await confirm_message.add_reaction(Emojis.confirmation)
        await confirm_message.add_reaction(Emojis.decline)

        def confirm_check(reaction: Reaction, user: User) -> bool:
            """Check is user who reacted from who this was requested, message is confirmation and emoji is valid."""
            return (
                reaction.emoji in (Emojis.confirmation, Emojis.decline)
                and reaction.message.id == confirm_message.id
                and user == self.players[1].user
            )

        try:
            reaction, _ = await self.ctx.bot.wait_for(
                "reaction_add",
                timeout=60.0,
                check=confirm_check
            )
        except TimeoutError:
            self.over = True
            self.canceled = True
            await confirm_message.delete()
            return False, "Running out of time... Cancelled game."

        await confirm_message.delete()
        if reaction.emoji == Emojis.confirmation:
            return True, None

        self.over = True
        self.canceled = True
        return False, "User declined"

# Mocked classes for testing purposes
class Context(MagicMock):
    async def send(self, content):
        return Message(id="msg_123", content=content)

    @property
    def bot(self):
        return MagicMock()



