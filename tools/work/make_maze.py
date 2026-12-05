"""Maze beat-the-clock video or maze pin (brand system).
usage: python make_maze.py video <maze_dir> <config.json> <out.html>   (config: hook, prompt, secs, endH, endSub, follow, tomorrow)
       python make_maze.py pin <maze_dir> <out.png> <headline>
maze_dir is relative to tools/work, e.g. ../maze/pool/circle-04."""
import json, os, sys
if sys.argv[1] == 'video':
    from make_video import build
    build({**json.load(open(sys.argv[3])), 'kind': 'maze', 'book': 'mazes', 'maze_dir': sys.argv[2]}, sys.argv[4])
else:
    from make_pins import maze_pin, render_pins
    d, name = os.path.split(sys.argv[3])
    render_pins({name[:-4]: maze_pin('mazes', sys.argv[4], f'{sys.argv[2]}/maze_ink.png', 'Green dot to red dot. Solution in the book.')}, d or '.')
