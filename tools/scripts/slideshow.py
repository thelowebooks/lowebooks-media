"""Turn carousel panels into a 1080x1920 slideshow reel (Facebook version of a carousel).
usage: python slideshow.py <out.mp4> <seconds_per_panel> <music_seed> <panel1.png> <panel2.png> ...
Panels keep clear of the bottom 20% and the right 140px; each fades and rises in, then slowly zooms."""
import json, os, sys
from render import video

out, per, seed, panels = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), sys.argv[4:]
imgs = ''.join(f'<img id="p{i}" src="file://{os.path.abspath(p)}">' for i, p in enumerate(panels))
html = f'''<!doctype html><meta charset="utf-8"><style>
html,body{{margin:0;background:#FFF5DC;width:1080px;height:1920px;overflow:hidden}}
img{{position:absolute;left:60px;top:300px;width:880px;height:1100px;opacity:0;transform-origin:50% 50%}}
</style>{imgs}<script>
const N={len(panels)}, PER={per};
window.DURATION=N*PER; window.EVENTS=[]; window.MUSIC={seed};
window.__ready=Promise.all([...document.images].map(i=>i.decode()));
function render(t){{for(let i=0;i<N;i++){{const el=document.getElementById('p'+i), lt=t-i*PER, on=lt>=0&&lt<PER;
const a=i===0?1:Math.min(1,lt/0.25); el.style.opacity=on?a:0;
if(on) el.style.transform=`translateY(${{(1-a)*40}}px) scale(${{1+0.025*lt/PER}})`;}}}}
</script>'''
tmp = out + '.html'
open(tmp, 'w').write(html)
video(tmp, 1080, 1920, out)
os.remove(tmp)
