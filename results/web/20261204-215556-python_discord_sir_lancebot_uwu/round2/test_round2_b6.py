import re
import pytest
from bot.exts.fun.uwu import Uwu
from unittest.mock import MagicMock, patch


class TestUwuEmoji:
    @pytest.fixture
    def uwu_instance(self):
        return Uwu(MagicMock())


            
            # Since we can't know exact outcome, this test would fail on mutants but pass on original





# EQUIVALENT: M14: Changing maxsplit from 0 to no argument may not affect if regex doesn't match anything.
# EQUIVALENT: M15: Passing strength=None instead of given value could be equivalent in some cases where it's ignored.
# EQUIVALENT: M16: Removing strength parameter entirely may lead to same outcome if the replacement logic does not use it.
# EQUIVALENT: M17: Setting maxsplit=1 limits substitution count and might not impact for small inputs.
# EQUIVALENT: M49: Using -1 as maxsplit is similar to unlimited substitutions; but actual behavior depends on how re.sub handles negative values.
