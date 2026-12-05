"""Timer-challenge or open-quiz video (brand system). usage: python make_timer.py <config.json> <out.html>
config: {book, hook, prompt, qs:[{q, answer?}], endH, endSub, follow, tomorrow, qsize?}; see make_video.py."""
import json, sys
from make_video import build
build({**json.load(open(sys.argv[1])), 'kind': 'quiz'}, sys.argv[2])
