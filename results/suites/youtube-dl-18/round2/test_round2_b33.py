import pytest
from youtube_dl.YoutubeDL import YoutubeDL




@ pytest.fixture(params=['None', '-3', '4.5'], ids=lambda v: f"Mutator M{v}: {type(v).__name__}")
def mutate_value(request):
    if request.param == "None":
        value = None
    elif request.param.isnumeric():
        value = float(request.param) // 1
    else:
        raise ValueError(f"Incorrect input '{request.param}'")


# EQUIVALENT: M370-378: These mutants use operations that do not change observable behavior.
