import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import patch
import time
import re
import string
import random
import os


# M111: Change '0%dd' to '0%DD'

# M112: Change 'mobj.group('field')' to 'mobj.group(None)'

# M113: Change 'mobj.group('field')' to 'mobj.group('XXfieldXX')'

# M114: Change 'mobj.group('field')' to 'mobj.group('FIELD')'

# M158: Change '+ self._num_downloads' to '* self._num_downloads'

# M175: Change '+ self._num_downloads' to '** self._num_downloads'

# M180: Change '+ self._num_downloads' to '>> self._num_downloads'

# M185: Change '+ self._num_downloads' to '<< self._num_downloads'

# M190: Change '+ self._num_downloads' to '| self._num_downloads'

# M195: Change '+ self._num_downloads' to '& self._num_downloads'
