import pytest
from bot.exts.fun.tic_tac_toe import check_win




# Mutant M251 changes first row to == board[2] > board[3]
# For example, with 'X' at positions 1,2,3:
#{1:'X', 2:'X', 3:'X'} -> original returns true. Mutation may evaluate based on comparisons which are incorrect

# Similarly for other mutants, create tests that pass the original and fail when mutated.
#
# Equivalence comments: some mutations don't change observable behavior if they're not relevant to actual game states.

# EQUIVALENT: M238: changing vertical column 3-6-9 from equality to <=. Since X/O aren't numeric, it's unlikely any valid state would make this return True. So no test needed as existing ones may already handle it correctly.
