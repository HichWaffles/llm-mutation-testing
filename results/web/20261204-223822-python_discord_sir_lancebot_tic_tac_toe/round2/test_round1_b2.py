import pytest
from bot.exts.fun.tic_tac_toe import check_win























# Mutant M11 is checking row 7-9 as board[8] == board[8] == board[9]
# This condition will always evaluate to (board[8] == board[9]) because the first part is true.
# So if in that line, for example, position 8 is 'X' but 9 is 'O', it's false.



    # The original checks column 3 as 3==6==9. If they're same, returns true. But mutant makes it check other columns which might not match.
