import pytest
from youtube_dl.YoutubeDL import YoutubeDL
import io
import tokenize
import itertools

def _merge(formats_info):
        format_1, format_2 = [f['format_id'] for f in formats_info]
        # The first format must contain the video and the
        # second the audio
        if formats_info[0].get('vcodec') == 'none':
            raise Exception('The first format must '
                              'contain the video, try using '
                              '"-f %s+%s"' % (format_2, format_1))
        output_ext = (
            formats_info[0]['ext']
            if self.params.get('merge_output_format') is None
            else self.params['merge_output_format'])
        return {
            'requested_formats': formats_info,
            'format': '%s+%s' % (formats_info[0].get('format'),
                                 formats_info[1].get('format')),
            'format_id': '%s+%s' % (formats_info[0].get('format_id'),
                                    formats_info[1].get('format_id')),
            'width': formats_info[0].get('width'),
            'height': formats_info[0].get('height'),
            'resolution': formats_info[0].get('resolution'),
            'fps': formats_info[0].get('fps'),
            'vcodec': formats_info[0].get('vcodec'),
            'vbr': formats_info[0].get('vbr'),
            'stretched_ratio': formats_info[0].get('stretched_ratio'),
            'acodec': formats_info[1].get('acodec'),
            'abr': formats_info[1].get('abr'),
            'ext': output_ext,
        }



