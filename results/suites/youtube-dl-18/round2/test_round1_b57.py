import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from youtube_dl.utils import sanitize_url

# Test for mutant M363
def test_process_ie_result_invalid_result_type_uppercase():
    ydl = YoutubeDL()
    ie_result = {'_type': 'invalid'}
    with pytest.raises(Exception) as exc_info:
        ydl.process_ie_result(ie_result)
    assert str(exc_info.value) == 'Invalid result type: invalid'

# Test for mutant M365

# Test for mutant M366

# Test for mutant M368

# Test for mutant M369

# Test for mutant M371

# Test for mutant M372

# Test for mutant M374

# Test for mutant M375

# Test for mutant M377
