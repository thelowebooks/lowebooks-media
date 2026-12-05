"""1000x1500 pins (and 1080x1350 question-only photo posts) in the Lowe Books brand system.
Import the builders and call render_pins({name: html}, outdir). Question text is supplied by a private
build script (kept out of this public repo)."""
import os
from playwright.sync_api import sync_playwright
from brand import BOOKS, CSS, e, vars_, header, footer

PIN_CSS = """
.frame{padding:56px 52px 50px;gap:36px}
.hd .logo{font-size:26px}.hd .chip{font-size:25px}
.bc{padding:60px 56px 52px;justify-content:space-between;gap:30px}
.ser{font-size:25px}
h1{font-size:92px;margin:22px 0 0}
.q{padding:54px 50px;font-size:60px;line-height:1.1}
.prompt{font-size:32px;font-weight:700;line-height:1.25}
.by{font-size:27px;font-weight:600;line-height:1.35;margin-top:14px}
.ft{font-size:27px}
ol{margin:0;padding:38px 42px;list-style:none;display:flex;flex-direction:column;gap:22px}
ol li{display:flex;gap:20px;font-family:'Bricolage';font-weight:700;font-size:36px;line-height:1.14}
ol li b{flex:0 0 52px;height:52px;border-radius:50%;background:var(--acc);color:var(--on);display:flex;align-items:center;justify-content:center;font-size:28px}
.opts{display:flex;flex-direction:column;gap:16px;margin-top:20px}
.opt{display:flex;align-items:center;gap:22px;padding:18px 28px;font-size:38px;font-weight:700;border-radius:26px}
.opt b{flex:0 0 56px;height:56px;border-radius:50%;background:var(--acc);color:var(--on);display:flex;align-items:center;justify-content:center;font-family:'Bricolage';font-size:32px}
.mz{align-self:center;width:700px;height:700px;padding:32px}
.mz img{width:100%;height:100%;object-fit:contain;display:block}
"""

def page(key, headline, middle, prompt, w=1000, h=1500, extra='', label=None, by=True):
    b = BOOKS[key]
    byline = f'<div class="by">{e(b["title"])} · by Rann Lowe</div>' if by else ''
    return f"""<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"><style>{vars_(key)}{CSS}{PIN_CSS}.frame{{width:{w}px;height:{h}px}}{extra}</style></head>
<body><div class="frame">{header(key)}<div class="bc"><div><div class="ser">{e(label or b['series'])}</div><h1 class="display">{e(headline)}</h1></div>
<div style="display:flex;flex-direction:column">{middle}</div><div><div class="prompt">{e(prompt)}</div>{byline}</div></div>{footer()}</div></body></html>"""

def hook_pin(key, headline, q, prompt, **kw):
    return page(key, headline, f'<div class="tile q display">{e(q)}</div>', prompt, **kw)

def mc_pin(key, headline, q, opts, prompt='Pick one. Answer in the description.'):
    o = ''.join(f'<div class="tile opt"><b>{l}</b><span>{e(t)}</span></div>' for l, t in zip('ABCD', opts))
    return page(key, headline, f'<div class="tile q display" style="font-size:50px;padding:40px 44px">{e(q)}</div><div class="opts">{o}</div>', prompt)

def list_pin(key, headline, items, prompt='Answers in the description.'):
    li = ''.join(f'<li><b>{i}</b><span>{e(t)}</span></li>' for i, t in enumerate(items, 1))
    return page(key, headline, f'<ol class="tile">{li}</ol>', prompt, extra='h1{font-size:76px}')

def maze_pin(key, headline, img, prompt):
    return page(key, headline, f'<div class="tile mz"><img src="{img}"></div>', prompt, extra='h1{font-size:72px}')

def question_post(key, q):
    """Question-only photo post (1080x1350): one personal question, answer in the comments."""
    return page(key, q, '', 'Tell us yours in the comments.', w=1080, h=1350, by=False,
                extra='h1{font-size:100px;margin-top:70px;line-height:1.08}.prompt{font-size:40px}.hd .logo,.hd .chip,.ft{font-size:30px}.ser{font-size:30px}')

def render_pins(pins, out, w=1000, h=1500):
    os.makedirs(out, exist_ok=True)
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(viewport={'width': w, 'height': h})
        for name, doc in pins.items():
            f = f'_pin_{name}.html'; open(f, 'w').write(doc)
            pg.goto('file://' + os.path.abspath(f)); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
            over = pg.evaluate("(()=>{const c=document.querySelector('.bc');return c.scrollHeight-c.clientHeight})()")
            if over > 2: print('OVERFLOW', name, over)
            pg.screenshot(path=f'{out}/{name}.png'); os.remove(f)
        br.close()
