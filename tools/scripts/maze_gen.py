"""Procedural maze generator (no book PDF needed). Writes the same files as maze_pool.py:
<outdir>/<name>/maze_ink.png, path_000.png..path_060.png, meta.json.
usage: python maze_gen.py <outdir> <shape> <number> [seed]
shape: rectangle | circle | square | hexagon. Names look like <shape>-g<number> so they never clash with book mazes.
These mazes are NOT in the book: do not say a generated maze or its solution is in the book."""
import sys, os, json, random, math
from collections import deque
from PIL import Image, ImageDraw
CORAL, GREEN, INK = (232, 85, 58), (46, 158, 91), (30, 30, 30)
SS = 3  # supersample

def mask_for(shape):
    if shape == 'rectangle': W, H = 20, 28; f = lambda x, y: True
    elif shape == 'square': W, H = 17, 17; f = lambda x, y: True
    elif shape == 'circle':
        W = H = 19; c = 9; f = lambda x, y: (x - c) ** 2 + (y - c) ** 2 <= 9.4 ** 2
    elif shape == 'hexagon':
        W, H = 21, 17
        def f(x, y):
            dx = abs(x + .5 - W / 2) / (W / 2); dy = abs(y + .5 - H / 2) / (H / 2)
            return dy <= 1 and dx + dy / 2 <= 1.0
    else: raise SystemExit('unknown shape')
    return W, H, {(x, y) for x in range(W) for y in range(H) if f(x, y)}

def carve(cells, rnd):
    start = rnd.choice(sorted(cells)); seen = {start}; stack = [start]; links = set()
    while stack:
        x, y = stack[-1]
        nb = [(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if (x + dx, y + dy) in cells and (x + dx, y + dy) not in seen]
        if not nb: stack.pop(); continue
        n = rnd.choice(nb); seen.add(n); links.add(frozenset(((x, y), n))); stack.append(n)
    return links

def bfs(src, links, cells):
    adj = {c: [] for c in cells}
    for l in links:
        a, b = tuple(l); adj[a].append(b); adj[b].append(a)
    prev = {src: None}; q = deque([src]); order = []
    while q:
        c = q.popleft(); order.append(c)
        for n in adj[c]:
            if n not in prev: prev[n] = c; q.append(n)
    return prev, order

def build(shape, number, seed, outdir):
    rnd = random.Random(seed)
    W, H, cells = mask_for(shape)
    cs, pad = 48, 30
    links = carve(cells, rnd)
    border = [c for c in cells if any((c[0] + dx, c[1] + dy) not in cells for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
    # start: a boundary cell; exit: the boundary cell farthest from it by maze distance (so the route is long)
    best = None
    for s in rnd.sample(sorted(border), min(12, len(border))):
        prev, order = bfs(s, links, cells)
        def depth(c):
            n = 0
            while prev[c] is not None: c = prev[c]; n += 1
            return n
        e = max((c for c in border if abs(c[0] - s[0]) + abs(c[1] - s[1]) > 8), key=depth)
        if best is None or depth(e) > best[0]: best = (depth(e), s, e)
    _, s, e = best
    prev, _ = bfs(s, links, cells)
    path = [e]
    while prev[path[-1]] is not None: path.append(prev[path[-1]])
    path.reverse()
    w, h = W * cs + 2 * pad, H * cs + 2 * pad
    k = SS; img = Image.new('L', (w * k, h * k), 0); d = ImageDraw.Draw(img); lw = 9 * k
    def P(x, y): return ((pad + x * cs) * k, (pad + y * cs) * k)
    def wall(a, b): d.line([P(*a), P(*b)], fill=255, width=lw)
    def exit_dir(c):
        for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0)):
            if (c[0] + dx, c[1] + dy) not in cells: return (dx, dy)
    openings = {s: exit_dir(s), e: exit_dir(e)}
    for (x, y) in cells:
        for dx, dy, a, b in ((0, -1, (x, y), (x + 1, y)), (1, 0, (x + 1, y), (x + 1, y + 1)), (0, 1, (x, y + 1), (x + 1, y + 1)), (-1, 0, (x, y), (x, y + 1))):
            n = (x + dx, y + dy)
            if n in cells:
                if dx + dy > 0 and frozenset(((x, y), n)) not in links: wall(a, b)   # interior wall, drawn once
                elif dx + dy < 0 and False: pass
            else:
                if openings.get((x, y)) == (dx, dy): continue
                wall(a, b)
    # round joints
    for (x, y) in cells:
        for ox, oy in ((0, 0), (1, 0), (0, 1), (1, 1)):
            cx, cy = P(x + ox, y + oy)
            r = lw // 2; d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=0)
    img = img.resize((w, h), Image.LANCZOS)
    # re-draw joints properly: ink = alpha of drawn walls (round caps from line ends are enough at this width)
    img = Image.new('L', (w * k, h * k), 0); d = ImageDraw.Draw(img)
    segs = []
    for (x, y) in cells:
        for dx, dy, a, b in ((0, -1, (x, y), (x + 1, y)), (1, 0, (x + 1, y), (x + 1, y + 1)), (0, 1, (x, y + 1), (x + 1, y + 1)), (-1, 0, (x, y), (x, y + 1))):
            n = (x + dx, y + dy)
            if n in cells:
                if (dx > 0 or dy > 0) and frozenset(((x, y), n)) not in links: segs.append((a, b))
            elif openings.get((x, y)) != (dx, dy): segs.append((a, b))
    for a, b in segs:
        d.line([P(*a), P(*b)], fill=255, width=lw)
        for q in (a, b):
            cx, cy = P(*q); r = lw // 2; d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=255)
    img = img.resize((w, h), Image.LANCZOS)
    ink = Image.new('RGBA', (w, h), (*INK, 0)); ink.putalpha(img)
    cen = lambda c: (pad + (c[0] + .5) * cs, pad + (c[1] + .5) * cs)
    dd = ImageDraw.Draw(ink); r = max(10, w // 45)
    for c, col in ((s, GREEN), (e, CORAL)):
        cx, cy = cen(c); dd.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    out = f'{outdir}/{shape}-g{number:02d}'; os.makedirs(out, exist_ok=True)
    ink.save(f'{out}/maze_ink.png')
    # solution as a polyline, drawn progressively over 60 frames (by length)
    pts = [cen(c) for c in path]
    seglen = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; total = sum(seglen)
    pw = 14
    for i in range(61):
        fr = Image.new('RGBA', (w * 2, h * 2), (0, 0, 0, 0)); fd = ImageDraw.Draw(fr)
        target = total * i / 60; acc = 0; drawn = [pts[0]]
        for j, L in enumerate(seglen):
            if acc + L <= target: drawn.append(pts[j + 1]); acc += L
            else:
                t = (target - acc) / L if L else 0
                drawn.append((pts[j][0] + (pts[j + 1][0] - pts[j][0]) * t, pts[j][1] + (pts[j + 1][1] - pts[j][1]) * t)); break
        if i and len(drawn) > 1:
            P2 = [(x * 2, y * 2) for x, y in drawn]
            fd.line(P2, fill=(*CORAL, 255), width=pw * 2, joint='curve')
            for x, y in (P2[0], P2[-1]): fd.ellipse([x - pw, y - pw, x + pw, y + pw], fill=(*CORAL, 255))
        fr.resize((w, h), Image.LANCZOS).save(f'{out}/path_{i:03d}.png', optimize=True)
    meta = dict(w=w, h=h, shape=shape, number=number, generated=True, seed=seed, path_cells=len(path),
                start=[int(cen(s)[0]), int(cen(s)[1])], end=[int(cen(e)[0]), int(cen(e)[1])])
    json.dump(meta, open(f'{out}/meta.json', 'w')); print(out, meta)

if __name__ == '__main__':
    outdir, shape, number = sys.argv[1], sys.argv[2], int(sys.argv[3])
    build(shape, number, int(sys.argv[4]) if len(sys.argv) > 4 else number * 7919 + len(shape), outdir)
