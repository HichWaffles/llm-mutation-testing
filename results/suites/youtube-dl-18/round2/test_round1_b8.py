import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from youtube_dl.utils import sanitize_url
import json

# Test for mutant M537: if result_type is 'video':

# Test for mutant M538: elif result_type is 'url':

# Test for mutant M543: if ((extract_flat is not 'in_playlist' and 'playlist' in extra_info) or

# Test for mutant M544: elif result_type is not 'url':

# Test for mutant M560: extract_flat == True):

# Test for mutant M561: extract_flat > True):

# Test for mutant M562: extract_flat >= True):

# Test for mutant M571: if not result_type in ('url', 'url_transparent'):

# Test for mutant M572: if not self.params.get('forcejson', False):

# Test for mutant M584: def process_ie_result(self, ie_result, download=False, extra_info={}):
