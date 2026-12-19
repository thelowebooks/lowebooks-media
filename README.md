# Lowe Books media

Public media host for the Lowe Books social accounts (thelowebooks). Buffer reads the images and videos from the GitHub Pages address of this repository:
https://thelowebooks.github.io/lowebooks-media/

- `YYYY-wNN/` weekly media (pins, carousels, videos)
- `tools/work/` HTML templates and `base.css`/`anim.js` (brand look)
- `tools/scripts/render.py` renders templates to PNG or MP4 (needs Playwright, ffmpeg, `npm install` inside `tools/work`)
- `tools/maze/assets/` maze image and solution frames used by the maze video
- `tools/review/build.py` builds the weekly review page
- `data/attribution_tags.csv` Amazon Attribution links per book and platform

## Mazes
- `tools/maze/pool/<shape>-<nn>/` 24 mazes from Easy Maze Puzzle Book for Seniors (6 each: rectangle, circle, square, hexagon), built with `tools/scripts/maze_pool.py` from the book interior PDF (the PDF is never committed).
- `tools/work/make_maze.py video ../maze/pool/<name> out.html` makes a 16 s maze video (opens on the maze, 10 s countdown, solution reveal, book card); `make_maze.py pin ...` makes a 1000x1500 maze pin.
- `tools/scripts/maze_gen.py <outdir> <shape> <number> [seed]` makes new mazes without the book PDF (names like `circle-g01`). They are not in the book: never say a generated maze or its solution is in the book. Standing rule (approved Dec 19): when the unused book mazes in tools/maze/pool run out and the maze book PDF has not been attached, use maze_gen.py for the weekly maze reels (next numbers: g02 and up).
- Each maze is used once: check `batches/*.json` for maze names already used. When fewer than 6 unused remain, ask Rares for the PDF to build more.

## Brand system (from week 2026-w50)
`tools/work/brand.py` holds the shared shell (cream page, header with book chip, accent card, footer) and the accent colour and series label per book.
`make_video.py` is the shared video shell used by `make_timer.py`, `make_trivia.py` and `make_maze.py`; `make_pins.py` and `make_carousel.py` use the same shell.
Maze videos: `make_maze.py video <maze_dir> <config.json> <out.html>`; maze pins: `make_maze.py pin <maze_dir> <out.png> <headline>`.

## Slideshow reels, music and photo pins (from week 2026-w51)
- `tools/scripts/slideshow.py` turns carousel panels into a 1080x1920 slideshow reel (the Facebook version of a carousel).
- `tools/scripts/music.py` synthesises the original music bed; a page sets `window.MUSIC` and `render.py` mixes it in.
- Videos keep text out of the bottom 20% and the right 140 px; the end card lasts 1.5 s.
- `tools/work/make_pins.py`: `photo_pin` (family E, Pexels scene), `page_pin` (family A), `gift_pin` (family C).
