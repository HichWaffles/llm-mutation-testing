import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from youtube_dl.utils import sanitize_url
import json

# Test for mutant M11: if self.params.get('forcejson', False):

# Test for mutant M12: if self.params.get('forcejson', ):

# Test for mutant M13: if self.params.get('XXforcejsonXX', False):

# Test for mutant M14: if self.params.get('FORCEJSON', False):

# Test for mutant M15: if self.params.get('forcejson', True):

# Test for mutant M16: self.to_stdout(json.dumps(ie_result))

# Test for mutant M17: self.to_stdout(json.dumps(None))

# Test for mutant M18: self.add_extra_info(None, extra_info)

# Test for mutant M19: return self.process_video_result(ie_result, download=None)

# Test for mutant M20: return self.process_video_result(ie_result, )
