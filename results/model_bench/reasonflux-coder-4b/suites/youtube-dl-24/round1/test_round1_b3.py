import pytest
from youtube_dl.utils import _match_one, parse_filesize
import re
import operator
# Removed import of compat_str as it's not available
