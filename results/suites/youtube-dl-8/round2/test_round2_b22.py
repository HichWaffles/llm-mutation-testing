import pytest
from youtube_dl.YoutubeDL import YoutubeDL




def test_group_best_worst_combo():
    ydl = YoutubeDL()
    selector = {
        'type': 'GROUP',
        'selector': [
            {"type": "PICKFIRST", 
             "selector": [{"type": "SINGLE", "selector": "best"}, {"type": "SINGLE", "selector": "worst"}]},
            {"type": "MERGE", "selector": [None, None]}
        ]
    }
    
    # No specific format is expected to be yielded
