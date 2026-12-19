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

def list_pin(key, headline, items, prompt='Answers in the description.', fs=None):
    li = ''.join(f'<li><b>{i}</b><span>{e(t)}</span></li>' for i, t in enumerate(items, 1))
    return page(key, headline, f'<ol class="tile">{li}</ol>', prompt, extra='h1{font-size:76px}' + (f'ol li{{font-size:{fs}px}}' if fs else ''))

def maze_pin(key, headline, img, prompt):
    return page(key, headline, f'<div class="tile mz"><img src="{img}"></div>', prompt, extra='h1{font-size:72px}')

def question_post(key, q):
    """Question-only photo post (1080x1350): one personal question, answer in the comments."""
    return page(key, q, '', 'Tell us yours in the comments.', w=1080, h=1350, by=False,
                extra='h1{font-size:100px;margin-top:70px;line-height:1.08}.prompt{font-size:40px}.hd .logo,.hd .chip,.ft{font-size:30px}.ser{font-size:30px}')

PHOTO_CSS = """
.frame{width:1000px;height:1500px;padding:0;position:relative;display:block}
.bg{position:absolute;inset:0;width:1000px;height:1500px;object-fit:cover}
.pill{position:absolute;left:44px;right:44px;background:#FFF5DC;border-radius:999px;padding:18px 34px}
.pill.top{top:40px}.pill.bot{bottom:40px}
.pill .logo{font-size:26px}.pill .chip{font-size:24px}.pill .ft,.pill.ft{font-size:25px}
.pc{position:absolute;left:44px;right:44px;background:#FFF5DC;border-radius:48px;padding:46px 48px;border-top:20px solid var(--acc)}
.pc .ser{font-size:24px;color:var(--link)}
.pc h1{font-size:68px;margin:18px 0 0;line-height:1.05}
.pc .q{margin-top:30px;padding:36px 38px;background:var(--acc);color:var(--on);border-radius:30px;font-size:46px;line-height:1.14}
.pc .prompt{font-size:29px;margin-top:26px}.pc .by{font-size:25px}
"""

def photo_pin(key, photo, headline, q, prompt, pos='50% 50%', place='bottom', photo_h=1500):
    """Template family E: brand card over a Pexels scene photo. photo is a path relative to tools/work."""
    b = BOOKS[key]
    edge = 'bottom:140px' if place == 'bottom' else 'top:150px'
    return f"""<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"><style>{vars_(key)}{CSS}{PHOTO_CSS}</style></head>
<body><div class="frame"><img class="bg" src="{photo}" style="object-position:{pos}">
<div class="pill top">{header(key)}</div>
<div class="pc bc-photo" style="{edge}"><div class="ser">{e(b['series'])}</div><h1 class="display">{e(headline)}</h1><div class="q display">{e(q)}</div>
<div class="prompt">{e(prompt)}</div><div class="by">{e(b['title'])} · by Rann Lowe</div></div>
<div class="pill bot">{footer()}</div></div></body></html>"""

def page_pin(key, headline, items, prompt, start=1, fs=37, lines=2):
    """Template family A: a close-up question set laid out like a page, with writing lines."""
    li = ''.join(f'<div class="pq"><p><b>{i}.</b> {e(t)}</p>' + '<i></i>' * lines + '</div>' for i, t in enumerate(items, start))
    b = BOOKS[key]
    css = """.hd .logo{font-size:26px}.hd .chip{font-size:25px}.ft{font-size:27px}
.frame{width:1000px;height:1500px;padding:56px 52px 50px;gap:30px}
h1{font-size:74px;margin:0;color:var(--link)}
.sheet{flex:1;color:#1E1A16;background:#fff;border-radius:18px;padding:52px 60px;box-shadow:0 14px 40px rgba(30,26,22,.16);display:flex;flex-direction:column;justify-content:space-between}
.pq p{margin:0;font-size:FSpx;font-weight:600;line-height:1.3}
.pq i{display:block;height:39px;border-bottom:2px solid #CFC6AF}
.under{font-size:29px;font-weight:700}""".replace("FS", str(fs))
    return f"""<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"><style>{vars_(key)}{CSS}{css}</style></head>
<body><div class="frame">{header(key)}<h1 class="display">{e(headline)}</h1><div class="sheet bc">{li}</div>
<div class="under">{e(prompt)} {e(b['title'])}, by Rann Lowe.</div>{footer()}</div></body></html>"""

def gift_pin(key, headline, kicker, points, prompt, img=None):
    """Template family C: gift or occasion pin on the cream background."""
    b = BOOKS[key]
    css = """.hd .logo{font-size:26px}.hd .chip{font-size:25px}.ft{font-size:27px}
.frame{width:1000px;height:1500px;padding:56px 52px 50px;gap:34px}
.kick{align-self:flex-start;background:var(--acc);color:var(--on);border-radius:999px;padding:16px 34px;font-size:30px;font-weight:800;letter-spacing:.1em;text-transform:uppercase}
h1{font-size:96px;margin:0;line-height:1.04}
.box{flex:1;min-height:0;background:var(--acc);color:var(--on);border-radius:56px;padding:48px 52px;display:flex;flex-direction:column;justify-content:space-between;gap:26px}
.pt{background:#FFF5DC;color:#1E1A16;border-radius:28px;padding:28px 34px;font-size:38px;font-weight:700;line-height:1.2}
.ttl{font-size:31px;font-weight:700;line-height:1.3}
.mz{align-self:center;background:#FFF5DC;border-radius:32px;padding:28px;width:520px;height:520px}
.mz img{width:100%;height:100%;object-fit:contain;display:block}"""
    inner = (f'<div class="mz"><img src="{img}"></div>' if img else '') + ''.join(f'<div class="pt">{e(t)}</div>' for t in points)
    return f"""<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"><style>{vars_(key)}{CSS}{css}</style></head>
<body><div class="frame">{header(key)}<div class="kick">{e(kicker)}</div><h1 class="display">{e(headline)}</h1>
<div class="box bc">{inner}<div class="ttl">{e(prompt)}<br>{e(b['title'])} · by Rann Lowe</div></div>{footer()}</div></body></html>"""

def render_pins(pins, out, w=1000, h=1500):
    os.makedirs(out, exist_ok=True)
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(viewport={'width': w, 'height': h})
        for name, doc in pins.items():
            f = f'_pin_{name}.html'; open(f, 'w').write(doc)
            pg.goto('file://' + os.path.abspath(f)); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
            over = pg.evaluate("(()=>{const c=document.querySelector('.bc');return c?c.scrollHeight-c.clientHeight:0})()")
            if over > 2: print('OVERFLOW', name, over)
            pg.screenshot(path=f'{out}/{name}.png'); os.remove(f)
        br.close()
