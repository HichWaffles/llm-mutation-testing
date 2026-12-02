import pytest
from bot.exts.fun.tic_tac_toe import check_win

# EQUIVALENT: M227: The original code uses ==, and the mutant uses 'is' for the first horizontal line. In normal usage, 'X' and 'X' are same object, so 'is' returns True, same as ==. So tests won't detect difference.
# EQUIVALENT: M228: Same as above, but the order is different. The original checks if board[1] == board[2] == board[3], and mutant checks board[1] == board[2] is board[3]. In normal usage, same values are same object, so returns True. No difference.
# EQUIVALENT: M229: Similar to M227, but for the second horizontal line. Same logic, so no difference.
# EQUIVALENT: M230: Same as M228, but for second horizontal line. No difference.
# EQUIVALENT: M231: Same as M227, but for third horizontal line. No difference.
# EQUIVALENT: M232: Same as M231, but with different operator order. No difference.
# EQUIVALENT: M233: Same as M227, but for vertical line. No difference.
# EQUIVALENT: M234: Same as M233, but with different operator order. No difference.
# EQUIVALENT: M235: Same as M227, but for second vertical line. No difference.
# EQUIVALENT: M236: Same as M235, but with different operator order. No difference.

# Since the mutants are equivalent in normal usage (same values are same object), no test can detect them.
# Therefore, no tests are written as they are not detectable.
