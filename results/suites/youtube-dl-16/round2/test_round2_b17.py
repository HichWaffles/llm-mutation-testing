import pytest
from youtube_dl.utils import dfxp2srt
from hypothesis import given, strategies as st

# Test for mutant M82: Change 'div' to 'XXdivXX'

# Test for mutant M83: Change 'div' to 'DIV'

# Test for mutant M84: Change ele = xpath_element(dfxp, [_x('.//ttml:' + p), './/' + p]) to ele = None

# Test for mutant M85: Change ele = xpath_element(dfxp, [_x('.//ttml:' + p), './/' + p]) to ele = xpath_element(dfxp, [_x('XX.//ttml:XX' + p), './/' + p])

# Test for mutant M86: Change ele = xpath_element(dfxp, [_x('.//ttml:' + p), './/' + p]) to ele = xpath_element(dfxp, [_x('.//ttml:' + p), 'XX.//XX' + p])

# Test for mutant M87: Change style = styles.get(ele.get('style')) to style = None

# Test for mutant M88: Change style = styles.get(ele.get('style')) to style = styles.get(None)

# Test for mutant M89: Change style = styles.get(ele.get('style')) to style = styles.get(ele.get(None))

# Test for mutant M90: Change style = styles.get(ele.get('style')) to style = styles.get(ele.get('XXstyleXX'))

# Test for mutant M91: Change style = styles.get(ele.get('style')) to style = styles.get(ele.get('STYLE'))
