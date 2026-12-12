"""5-slide carousel (1080x1350) in the brand system; render with render.py still <html> 1080 1350 <prefix> 0 1 2 3 4
usage: python make_carousel.py <config.json> <out.html>
config: {book, h0, p0, qs:[{q,hint}], endH, followcard?, saveSub?, followSub?}
followcard: true makes the last slide a "save and follow" card instead of the book card."""
import json, sys
from brand import BOOKS, CSS, e, vars_, header, footer
c = json.load(open(sys.argv[1])); key = c['book']; b = BOOKS[key]

def slide(i, inner):
    return f'<section class="slide" id="s{i}">{header(key)}<div class="bc"><div class="top ser"><span>{e(b["series"])}</span><span>{i+1} / 5</span></div>{inner}</div>{footer()}</section>'

if c.get('photo'):
    s = [f'<section class="slide ph" id="s0"><img class="bg" src="{c["photo"]}" style="object-position:{c.get("pos", "50% 50%")}"><div class="pill">{header(key)}</div>'
         f'<div class="pc" style="{c.get("edge", "bottom:56px")}"><div class="ser">{e(b["series"])} · 1 / 5</div><h1 class="display">{e(c["h0"])}</h1><div class="prompt">{e(c["p0"])} Swipe →</div></div></section>']
else:
    s = [slide(0, f'<div><h1 class="display">{e(c["h0"])}</h1></div><div class="prompt">{e(c["p0"])} Swipe →</div>')]
for i, q in enumerate(c['qs'], 1):
    s.append(slide(i, f'<div class="tile qq"><div class="n display">{i}</div><div class="display q">{e(q["q"])}</div></div><div class="prompt">{e(q["hint"])}</div>'))
if c.get('followcard'):
    end = f'<div><h1 class="display">{e(c["endH"])}</h1><p>{e(c["saveSub"])}</p></div><div class="tile fl"><div class="display">Follow @thelowebooks</div><p>{e(c["followSub"])}</p></div>'
else:
    end = f'<div><h1 class="display">{e(c["endH"])}</h1></div><div class="tile fl"><div class="display">{e(b["title"])}</div><p>by Rann Lowe · on Amazon</p></div>'
s.append(slide(4, end))
page = f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"><style>{vars_(key)}{CSS}
.frame{{width:1080px;height:1350px}}
.slide{{position:absolute;inset:0;display:none;flex-direction:column;padding:56px 54px 50px;gap:36px}}
.hd .logo,.hd .chip,.ft{{font-size:29px}}
.bc{{padding:60px 60px;justify-content:space-between;gap:30px}}
.top{{display:flex;justify-content:space-between;font-size:28px}}
h1{{font-size:112px;margin:0}} p{{font-size:40px;font-weight:600;margin:26px 0 0}}
.prompt{{font-size:40px;font-weight:700}}
.qq{{padding:54px 56px 66px}} .n{{font-size:190px;color:var(--link);line-height:.9;margin-bottom:34px}} .q{{font-size:76px;line-height:1.08}}
.fl{{padding:56px}} .fl .display{{font-size:64px}}
.slide.ph{{padding:0}} .bg{{position:absolute;inset:0;width:1080px;height:1350px;object-fit:cover}}
.pill{{position:absolute;left:44px;right:44px;top:40px;background:#FFF5DC;border-radius:999px;padding:18px 34px}}
.pc{{position:absolute;left:44px;right:44px;background:#FFF5DC;border-radius:48px;border-top:20px solid var(--acc);padding:48px 52px}}
.pc .ser{{font-size:27px;color:var(--link)}} .pc h1{{font-size:84px;margin:20px 0 26px;line-height:1.05}} .pc .prompt{{font-size:34px}}
</style></head><body><div class="frame">{"".join(s)}</div><script src="anim.js"></script>
<script>function render(n){{document.querySelectorAll('.slide').forEach((s,i)=>s.style.display=i===n?'flex':'none');}}</script></body></html>'''
open(sys.argv[2], 'w').write(page)
