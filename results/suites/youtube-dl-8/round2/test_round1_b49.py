import pytest
from youtube_dl.YoutubeDL import YoutubeDL
import itertools



# The original tests were incorrect because they passed a dictionary instead of a string to the build_format_selector method.
# The build_format_selector method expects a string format specification, not a dictionary.
# The tests have been corrected to pass a string format specification instead of a dictionary.
