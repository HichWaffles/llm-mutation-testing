# Bug reproduction

- reproduced: BugsInPy's own test fails on buggy (assertion, or the buggy code raises) and passes on fixed.
- missing_api: buggy fails only because the fix added the function the test calls. Excluded.
- both_fail: the test fails on both versions (environment problem). Excluded.
- buggy_passes: the test passes on both versions. Excluded.
Interpreters tried in order: 3.12, 3.10.

## tqdm: 9 / 9 reproduced

| bug | status | python | buggy exit | fixed exit | patched files | log |
|---|---|---|---|---|---|---|
| 1 | reproduced | 3.12 | [1] | [0] | tqdm/contrib/__init__.py | [buggy](logs/tqdm-1-py3.12-buggy.log) [fixed](logs/tqdm-1-py3.12-fixed.log) |
| 2 | reproduced | 3.12 | [1] | [0] | tqdm/std.py tqdm/utils.py | [buggy](logs/tqdm-2-py3.12-buggy.log) [fixed](logs/tqdm-2-py3.12-fixed.log) |
| 3 | reproduced | 3.12 | [1] | [0] | tqdm/_tqdm.py | [buggy](logs/tqdm-3-py3.12-buggy.log) [fixed](logs/tqdm-3-py3.12-fixed.log) |
| 4 | reproduced | 3.12 | [1] | [0] | tqdm/_tqdm.py | [buggy](logs/tqdm-4-py3.12-buggy.log) [fixed](logs/tqdm-4-py3.12-fixed.log) |
| 5 | reproduced | 3.12 | [1] | [0] | tqdm/_tqdm.py | [buggy](logs/tqdm-5-py3.12-buggy.log) [fixed](logs/tqdm-5-py3.12-fixed.log) |
| 6 | reproduced | 3.12 | [1] | [0] | tqdm/_tqdm.py | [buggy](logs/tqdm-6-py3.12-buggy.log) [fixed](logs/tqdm-6-py3.12-fixed.log) |
| 7 | reproduced | 3.10 | [1] | [0] | tqdm/_main.py | [buggy](logs/tqdm-7-py3.10-buggy.log) [fixed](logs/tqdm-7-py3.10-fixed.log) |
| 8 | reproduced | 3.12 | [1] | [0] | tqdm/_tqdm.py | [buggy](logs/tqdm-8-py3.12-buggy.log) [fixed](logs/tqdm-8-py3.12-fixed.log) |
| 9 | reproduced | 3.12 | [1, 1] | [0, 0] | tqdm/_tqdm.py | [buggy](logs/tqdm-9-py3.12-buggy.log) [fixed](logs/tqdm-9-py3.12-fixed.log) |

## youtube-dl: 38 / 43 reproduced

| bug | status | python | buggy exit | fixed exit | patched files | log |
|---|---|---|---|---|---|---|
| 1 | reproduced | 3.12 | [1] | [0] | youtube_dl/utils.py | [buggy](logs/youtube-dl-1-py3.12-buggy.log) [fixed](logs/youtube-dl-1-py3.12-fixed.log) |
| 2 | reproduced | 3.12 | [1] | [0] | youtube_dl/extractor/common.py | [buggy](logs/youtube-dl-2-py3.12-buggy.log) [fixed](logs/youtube-dl-2-py3.12-fixed.log) |
| 3 | reproduced | 3.12 | [1] | [0] | youtube_dl/utils.py | [buggy](logs/youtube-dl-3-py3.12-buggy.log) [fixed](logs/youtube-dl-3-py3.12-fixed.log) |
| 4 | reproduced | 3.12 | [1] | [0] | youtube_dl/jsinterp.py | [buggy](logs/youtube-dl-4-py3.12-buggy.log) [fixed](logs/youtube-dl-4-py3.12-fixed.log) |
| 5 | reproduced | 3.12 | [1] | [0] | youtube_dl/utils.py | [buggy](logs/youtube-dl-5-py3.12-buggy.log) [fixed](logs/youtube-dl-5-py3.12-fixed.log) |
| 6 | reproduced | 3.12 | [1] | [0] | youtube_dl/utils.py | [buggy](logs/youtube-dl-6-py3.12-buggy.log) [fixed](logs/youtube-dl-6-py3.12-fixed.log) |
| 7 | reproduced | 3.12 | [1] | [0] | youtube_dl/utils.py | [buggy](logs/youtube-dl-7-py3.12-buggy.log) [fixed](logs/youtube-dl-7-py3.12-fixed.log) |
| 8 | reproduced | 3.12 | [1] | [0] | youtube_dl/YoutubeDL.py | [buggy](logs/youtube-dl-8-py3.12-buggy.log) [fixed](logs/youtube-dl-8-py3.12-fixed.log) |
| 9 | reproduced | 3.12 | [1] | [0] | youtube_dl/YoutubeDL.py | [buggy](logs/youtube-dl-9-py3.12-buggy.log) [fixed](logs/youtube-dl-9-py3.12-fixed.log) |
| 10 | reproduced | 3.12 | [1] | [0] | youtube_dl/utils.py | [buggy](logs/youtube-dl-10-py3.12-buggy.log) [fixed](logs/youtube-dl-10-py3.12-fixed.log) |
| 11 | reproduced | 3.12 | [1] | [0] | youtube_dl/utils.py | [buggy](logs/youtube-dl-11-py3.12-buggy.log) [fixed](logs/youtube-dl-11-py3.12-fixed.log) |
| 12 | reproduced | 3.12 | [1] | [0] | youtube_dl/YoutubeDL.py | [buggy](logs/youtube-dl-12-py3.12-buggy.log) [fixed](logs/youtube-dl-12-py3.12-fixed.log) |
| 13 | reproduced | 3.12 | [1] | [0] | youtube_dl/utils.py | [buggy](logs/youtube-dl-13-py3.12-buggy.log) [fixed](logs/youtube-dl-13-py3.12-fixed.log) |
| 14 | missing_api | 3.12 | [1] | [0] | youtube_dl/extractor/youtube.py | [buggy](logs/youtube-dl-14-py3.12-buggy.log) [fixed](logs/youtube-dl-14-py3.12-fixed.log) |
| 15 | reproduced | 3.12 | [1] | [0] | youtube_dl/utils.py | [buggy](logs/youtube-dl-15-py3.12-buggy.log) [fixed](logs/youtube-dl-15-py3.12-fixed.log) |
| 16 | reproduced | 3.12 | [1] | [0] | youtube_dl/postprocessor/ffmpeg.py youtube_dl/utils.py | [buggy](logs/youtube-dl-16-py3.12-buggy.log) [fixed](logs/youtube-dl-16-py3.12-fixed.log) |
| 17 | reproduced | 3.12 | [1] | [0] | youtube_dl/utils.py | [buggy](logs/youtube-dl-17-py3.12-buggy.log) [fixed](logs/youtube-dl-17-py3.12-fixed.log) |
| 18 | reproduced | 3.12 | [1] | [0] | youtube_dl/YoutubeDL.py | [buggy](logs/youtube-dl-18-py3.12-buggy.log) [fixed](logs/youtube-dl-18-py3.12-fixed.log) |
| 19 | reproduced | 3.12 | [1] | [0] | youtube_dl/YoutubeDL.py | [buggy](logs/youtube-dl-19-py3.12-buggy.log) [fixed](logs/youtube-dl-19-py3.12-fixed.log) |
| 20 | reproduced | 3.12 | [1] | [0] | youtube_dl/utils.py | [buggy](logs/youtube-dl-20-py3.12-buggy.log) [fixed](logs/youtube-dl-20-py3.12-fixed.log) |
| 21 | reproduced | 3.12 | [1] | [0] | youtube_dl/utils.py | [buggy](logs/youtube-dl-21-py3.12-buggy.log) [fixed](logs/youtube-dl-21-py3.12-fixed.log) |
| 22 | reproduced | 3.12 | [1] | [0] | youtube_dl/utils.py | [buggy](logs/youtube-dl-22-py3.12-buggy.log) [fixed](logs/youtube-dl-22-py3.12-fixed.log) |
| 23 | reproduced | 3.12 | [1] | [0] | youtube_dl/utils.py | [buggy](logs/youtube-dl-23-py3.12-buggy.log) [fixed](logs/youtube-dl-23-py3.12-fixed.log) |
| 24 | reproduced | 3.12 | [1] | [0] | youtube_dl/utils.py | [buggy](logs/youtube-dl-24-py3.12-buggy.log) [fixed](logs/youtube-dl-24-py3.12-fixed.log) |
| 25 | reproduced | 3.12 | [1] | [0] | youtube_dl/utils.py | [buggy](logs/youtube-dl-25-py3.12-buggy.log) [fixed](logs/youtube-dl-25-py3.12-fixed.log) |
| 26 | reproduced | 3.12 | [1] | [0] | youtube_dl/utils.py | [buggy](logs/youtube-dl-26-py3.12-buggy.log) [fixed](logs/youtube-dl-26-py3.12-fixed.log) |
| 27 | reproduced | 3.12 | [1] | [0] | youtube_dl/utils.py | [buggy](logs/youtube-dl-27-py3.12-buggy.log) [fixed](logs/youtube-dl-27-py3.12-fixed.log) |
| 28 | reproduced | 3.12 | [1] | [0] | youtube_dl/utils.py | [buggy](logs/youtube-dl-28-py3.12-buggy.log) [fixed](logs/youtube-dl-28-py3.12-fixed.log) |
| 29 | reproduced | 3.12 | [1] | [0] | youtube_dl/utils.py | [buggy](logs/youtube-dl-29-py3.12-buggy.log) [fixed](logs/youtube-dl-29-py3.12-fixed.log) |
| 30 | reproduced | 3.12 | [1] | [0] | youtube_dl/YoutubeDL.py | [buggy](logs/youtube-dl-30-py3.12-buggy.log) [fixed](logs/youtube-dl-30-py3.12-fixed.log) |
| 31 | reproduced | 3.12 | [1] | [0] | youtube_dl/extractor/minhateca.py youtube_dl/utils.py | [buggy](logs/youtube-dl-31-py3.12-buggy.log) [fixed](logs/youtube-dl-31-py3.12-fixed.log) |
| 32 | reproduced | 3.12 | [1] | [0] | youtube_dl/extractor/npo.py youtube_dl/utils.py | [buggy](logs/youtube-dl-32-py3.12-buggy.log) [fixed](logs/youtube-dl-32-py3.12-fixed.log) |
| 33 | reproduced | 3.12 | [1] | [0] | youtube_dl/extractor/drtv.py youtube_dl/utils.py | [buggy](logs/youtube-dl-33-py3.12-buggy.log) [fixed](logs/youtube-dl-33-py3.12-fixed.log) |
| 34 | reproduced | 3.12 | [1] | [0] | youtube_dl/utils.py | [buggy](logs/youtube-dl-34-py3.12-buggy.log) [fixed](logs/youtube-dl-34-py3.12-fixed.log) |
| 35 | reproduced | 3.12 | [1] | [0] | youtube_dl/extractor/arte.py youtube_dl/utils.py | [buggy](logs/youtube-dl-35-py3.12-buggy.log) [fixed](logs/youtube-dl-35-py3.12-fixed.log) |
| 36 | reproduced | 3.12 | [1] | [0] | youtube_dl/extractor/facebook.py | [buggy](logs/youtube-dl-36-py3.12-buggy.log) [fixed](logs/youtube-dl-36-py3.12-fixed.log) |
| 37 | reproduced | 3.12 | [1] | [0] | youtube_dl/utils.py | [buggy](logs/youtube-dl-37-py3.12-buggy.log) [fixed](logs/youtube-dl-37-py3.12-fixed.log) |
| 38 | missing_api | 3.12 | [1] | [0] | youtube_dl/extractor/facebook.py youtube_dl/utils.py | [buggy](logs/youtube-dl-38-py3.12-buggy.log) [fixed](logs/youtube-dl-38-py3.12-fixed.log) |
| 39 | missing_api | 3.12 | [1] | [0] | youtube_dl/extractor/facebook.py youtube_dl/utils.py | [buggy](logs/youtube-dl-39-py3.12-buggy.log) [fixed](logs/youtube-dl-39-py3.12-fixed.log) |
| 40 | missing_api | 3.12 | [1] | [0] | youtube_dl/downloader/f4m.py youtube_dl/utils.py | [buggy](logs/youtube-dl-40-py3.12-buggy.log) [fixed](logs/youtube-dl-40-py3.12-fixed.log) |
| 41 | reproduced | 3.12 | [1] | [0] | youtube_dl/utils.py | [buggy](logs/youtube-dl-41-py3.12-buggy.log) [fixed](logs/youtube-dl-41-py3.12-fixed.log) |
| 42 | missing_api | 3.12 | [1] | [0] | youtube_dl/extractor/clipsyndicate.py youtube_dl/extractor/metacritic.py youtube_dl/extractor/mtv.py youtube_dl/utils.py | [buggy](logs/youtube-dl-42-py3.12-buggy.log) [fixed](logs/youtube-dl-42-py3.12-fixed.log) |
| 43 | reproduced | 3.12 | [1] | [0] | youtube_dl/utils.py | [buggy](logs/youtube-dl-43-py3.12-buggy.log) [fixed](logs/youtube-dl-43-py3.12-fixed.log) |
