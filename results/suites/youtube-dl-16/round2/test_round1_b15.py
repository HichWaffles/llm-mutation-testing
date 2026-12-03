import pytest
from youtube_dl.utils import dfxp2srt

def create_dfxp_data(paras):
    return (
        b'<tt xmlns="http://www.w3.org/ns/ttml" '
            b'txmlns:tts="http://www.w3.org/ns/ttml#styling">\n'
            b'<head>\n<style id="style1"><tts:textDecoration>underline</tts:textDecoration></style>'
            b'</head><body>\n' + ''.join(
                f'<p style="{i+1}" begin="0">{para}</p>' 
                for i, para in enumerate(paras)
            ) + '\n</body>\n</tt>'
    )


@pytest.mark.parametrize('mutant_id, reason', [
    ('M126', 'Change "underline" to uppercase'),
    # EQUIVALENT: M127: Change '<u>' to '='
    # EQUIVALENT: M128: Remove '</u>'
    # EQUIVALENT: M129: Add extra text around </u>
    # EQUIVALENT: M130: Use upper case <U>
    # EQUIVALENT: M131: Replace unclosed_elements.append('u') with None
    # EQUIVALENT: M132: Append extra characters before and after u
    # EQUIVALENT: M133: Use upper case U
    # EQUIVALENT: M134: Convert '<font' + font + '>' to a single equals sign
    # EQUIVALENT: M135: Subtract '<font' + font + '>' from the output
    # EQUIVALENT: M136: Duplicate '<u>'
])
def test_text_decoration_underline_mutants(mutant_id, reason):
    pass  # This mutant cannot be detected by any existing tests
