"""Shared 1080x1920 video shell in the brand system (used by make_timer, make_trivia, make_maze).
cfg: {book, kind:'quiz'|'maze', hook, prompt, qs:[{q, options?, answer?}], maze_dir?, secs?, endH, endSub, follow?, tomorrow?}
Opens on question 1 (or the maze) with the timer running. Quiz without answers shows the next question directly."""
import json
from brand import BOOKS, CSS, e, vars_, header, footer

def build(cfg, out):
    key = cfg['book']; b = BOOKS[key]
    cfg.setdefault('series', b['series'])
    tpl = r'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"><style>__VARS____CSS__
.frame{width:1080px;height:1920px;padding:130px 60px 200px;gap:40px}
.hd .logo,.hd .chip{font-size:32px}.ft{font-size:31px}
.scene{padding:56px 56px 52px;align-items:center;justify-content:space-between;gap:24px;text-align:center}
.ser{font-size:34px}
.hook{font-size:72px;line-height:1.04;margin-top:22px}
.card2{width:100%;padding:50px 48px;font-size:__QSIZE__px;line-height:1.1;text-align:left}
.count{font-size:32px;font-weight:800;letter-spacing:.14em;text-transform:uppercase}
.opts{display:flex;flex-direction:column;gap:18px;width:100%}
.opt{display:flex;align-items:center;gap:26px;padding:13px 30px;font-size:46px;font-weight:700;text-align:left;border-radius:28px}
.opt b{flex:0 0 66px;height:66px;border-radius:50%;background:var(--acc);color:var(--on);display:flex;align-items:center;justify-content:center;font-family:'Bricolage';font-size:40px}
.opt.good{background:#1E1A16;color:#FFF5DC;transform:scale(1.03)} .opt.dim{opacity:.35}
.foot{height:210px;flex:0 0 auto;display:flex;align-items:center;justify-content:center;width:100%}
.timer{position:relative;width:200px;height:200px}
.timer svg{position:absolute;inset:0}
.timer .num{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:112px}
.answer{display:none;font-size:74px;line-height:1.05}
.answer small{display:block;font-size:30px;letter-spacing:.18em;text-transform:uppercase;margin-bottom:10px;font-family:'DM Sans'}
.prompt{font-size:40px;font-weight:700}
.mz{width:810px;height:810px;position:relative;flex:0 0 auto}
.mz img{position:absolute;left:36px;top:36px;width:738px;height:738px;object-fit:contain}
.secs{font-size:130px;line-height:1}
.bar{width:100%;height:18px;border-radius:9px;background:rgba(255,245,220,.28);overflow:hidden}.bar div{height:100%;background:#FFF5DC}
h1{font-size:112px;margin:30px 0 0}
.sub{font-size:44px;font-weight:600;margin-top:28px}
.follow{width:100%;padding:44px 36px;font-size:66px;line-height:1.08}
.tmr{font-size:50px;font-weight:700;line-height:1.15}
.bk{font-size:32px;font-weight:600;line-height:1.4}
.wrap{flex:1;position:relative;min-height:0}
.wrap .bc{position:absolute;inset:0;opacity:0}
</style></head><body><div class="frame">__HEADER__
<div class="wrap">
<div class="bc scene" id="play"></div>
<div class="bc scene" id="end"><div><div class="ser">__SERIES__</div><h1 class="display">__ENDH__</h1><div class="sub">__ENDSUB__</div></div>
<div class="tile follow display">__FOLLOW__</div><div class="tmr display">__TOMORROW__</div><div class="bk">__TITLE__<br>by Rann Lowe · on Amazon</div></div>
</div>__FOOTER__</div>
<script src="anim.js"></script><script>
const C = __CFG__, L='ABCD', TIME=5;
const play=document.getElementById('play'), end=document.getElementById('end');
const head = `<div><div class="ser">${C.series}</div><div class="hook display">${C.hook}</div></div>`;
let END, PRE=[];
window.EVENTS=[];
if (C.kind==='maze') {
  const SECS=C.secs||10, DRAW=SECS<10?1.5:2.0; END=SECS+(SECS<10?2.4:3.2);
  play.innerHTML = head + `<div style="width:100%;height:170px"><div class="secs display" id="secs"></div><div class="bar" id="barw"><div id="bar"></div></div></div><div class="tile mz"><img src="${C.maze_dir}/maze_ink.png"><img id="path" src="${C.maze_dir}/path_000.png" style="opacity:0"></div><div class="prompt">${C.prompt}</div>`;
  for(let s=1;s<SECS;s++) EVENTS.push([s>=SECS-3?'tickhi':'tick',s]); EVENTS.push(['ding',SECS]);
  for(let i=0;i<=60;i++){const im=new Image(); PRE.push(new Promise(r=>{im.onload=r;im.onerror=()=>r()})); im.src=`${C.maze_dir}/path_${String(i).padStart(3,'0')}.png`;}
  window.draw=t=>{const up=t>=SECS; document.getElementById('secs').textContent=up?"Time's up":Math.ceil(SECS-t);
    document.getElementById('barw').style.visibility=up?'hidden':'visible'; document.getElementById('bar').style.width=clamp((SECS-t)/SECS,0,1)*100+'%';
    const p=document.getElementById('path'); if(t>=SECS+0.4){p.src=`${C.maze_dir}/path_${String(Math.round(clamp((t-SECS-0.4)/DRAW,0,1)*60)).padStart(3,'0')}.png`;p.style.opacity=1}else p.style.opacity=0;};
} else {
  const QS=C.qs, HAS=!!QS[0].answer, PER=HAS?6.5:5; END=QS.length*PER;
  play.innerHTML = head + `<div class="count" id="count"></div><div class="tile card2 display" id="qtext"></div><div class="opts" id="opts"></div>
  <div class="foot"><div class="timer" id="timer"><svg viewBox="0 0 260 260"><circle cx="130" cy="130" r="112" fill="none" stroke="currentColor" opacity=".22" stroke-width="18"/><circle id="ring" cx="130" cy="130" r="112" fill="none" stroke="currentColor" stroke-width="18" stroke-linecap="round" stroke-dasharray="703.7" transform="rotate(-90 130 130)"/></svg><div class="num display" id="num">5</div></div><div class="answer display" id="answer"></div></div><div class="prompt">${C.prompt}</div>`;
  QS.forEach((_,i)=>{const s=i*PER; EVENTS.push(['pop',s]); for(let k=1;k<TIME;k++)EVENTS.push([k>=3?'tickhi':'tick',s+k]); if(HAS)EVENTS.push(['ding',s+TIME]);});
  window.draw=t=>{const i=Math.min(QS.length-1,Math.floor(t/PER)), lt=t-i*PER, d=QS[i], rev=HAS&&lt>=TIME;
    document.getElementById('count').textContent=(QS.length>1?`Question ${i+1} of ${QS.length} · `:'')+'5 seconds';
    document.getElementById('qtext').textContent=d.q;
    const od=document.getElementById('opts'); od.style.display=d.options?'flex':'none';
    if(d.options) od.innerHTML=d.options.map((o,k)=>`<div class="tile opt${rev?(L[k]===d.answer?' good':' dim'):''}"><b>${L[k]}</b><span>${o}</span></div>`).join('');
    document.getElementById('timer').style.display=rev?'none':'block';
    const a=document.getElementById('answer'); a.style.display=rev?'block':'none';
    if(rev) a.innerHTML='<small>Answer</small>'+(d.options?d.answer+': '+d.options[L.indexOf(d.answer)]:d.answer);
    document.getElementById('num').textContent=Math.max(1,TIME-Math.floor(lt));
    document.getElementById('ring').style.strokeDashoffset=703.7*clamp(lt/TIME,0,1);};
}
EVENTS.push(['ding',END]);
window.DURATION=END+4;
window.__ready=Promise.all([document.fonts.ready,...PRE]).then(()=>true);
function render(t){const a=t<END; play.style.opacity=a?1:0; end.style.opacity=a?0:Math.min(1,(t-END)/0.25); if(a) window.draw(t);}
</script></body></html>'''
    rep = {'__VARS__': vars_(key), '__CSS__': CSS, '__QSIZE__': str(cfg.get('qsize', 66)), '__HEADER__': header(key), '__FOOTER__': footer(),
           '__SERIES__': e(cfg['series']), '__ENDH__': e(cfg['endH']), '__ENDSUB__': e(cfg['endSub']), '__FOLLOW__': e(cfg['follow']),
           '__TOMORROW__': e(cfg['tomorrow']), '__TITLE__': e(b['title']), '__CFG__': json.dumps(cfg, ensure_ascii=False)}
    for k, v in rep.items():
        tpl = tpl.replace(k, v)
    open(out, 'w', encoding='utf-8').write(tpl)
    print('wrote', out)
