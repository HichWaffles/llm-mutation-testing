import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from youtube_dl.utils import sanitize_url
import json

# Test cases for process_ie_result method


# Mutant M31: if self.params.get('forcejson', False):

# Mutant M32: if self.params.get('forcejson', ):

# Mutant M33: if self.params.get('XXforcejsonXX', False):

# Mutant M34: if self.params.get('FORCEJSON', False):

# Mutant M35: if self.params.get('forcejson', True):

# Mutant M36: self.to_stdout(json.dumps(ie_result))

# Mutant M37: self.to_stdout(json.dumps(None))

# Mutant M38: if result_type == 'video':

# Mutant M39: if result_type == 'VIDEO':

# Mutant M40: self.add_extra_info(ie_result, extra_info)
