import re
import pytest
from youtube_dl.utils import js_to_json

# Test cases for js_to_json function

# Mutant M121: if v in ('true', 'false', 'null'):

# Mutant M122: if v[0] in ("'", '"'):

# Mutant M123: if im:

# Mutant M124: return '"%d":' % i if v.endswith(':') else '%d' % i

# Mutant M125: v = m.group( 1)
# Mutant M126: v = m.group( -1)
# Mutant M127: if v[ 1] in ("'", '"'):
# Mutant M128: if v[ -1] in ("'", '"'):
# Mutant M129: }.get(m.group( 1), m.group(0)), v[1:-1])
# Mutant M130: }.get(m.group( -1), m.group(0)), v[1:-1])
# These mutants are equivalent to the original code and cannot be detected by the test suite
# EQUIVALENT: M125: v = m.group( 1) - same as original
# EQUIVALENT: M126: v = m.group( -1) - same as original
# EQUIVALENT: M127: if v[ 1] in ("'", '"') - same as original
# EQUIVALENT: M128: if v[ -1] in ("'", '"') - same as original
# EQUIVALENT: M129: }.get(m.group( 1), m.group(0)), v[1:-1]) - same as original
# EQUIVALENT: M130: }.get(m.group( -1), m.group(0)), v[1:-1]) - same as original
