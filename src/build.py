"""python3 build.py [en ar]: text (<lang>.py) + figures and camera poses (story.py) -> ../index.html, ../ar/index.html, ../app.js"""
import json,subprocess,sys,os,importlib
import story
E=lambda s:str(s)
BOOT='''<script>(function(r){if(/[?&]embed/.test(location.search))r.classList.add('framed');function f(){var w=innerWidth;r.classList.toggle('nar',w<=760||(!r.classList.contains('framed')&&w/innerHeight<1.15))}f();addEventListener('resize',f)})(document.documentElement)</script>'''
def bars(rows,mx,unit=''):
    return '<div class="bars">'+''.join(f'<div class="b"><span>{l}{f"<small>{s}</small>" if s else ""}</span><i><u class="bar{" hot" if h else ""}" style="width:{v/mx*82:.2f}%"></u><span class="val" style="inset-inline-start:{v/mx*82:.2f}%">{t}</span></i></div>' for l,s,v,t,h in rows)+'</div>'
def table(head,rows):return '<table class="tb"><tr>'+''.join(f'<th scope="col">{h}</th>' for h in head)+'</tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</table>'
def page(lang):
    L=importlib.import_module(lang).L;cfg=story.make(L);B='' if lang=='en' else '../';cfg['base']=B;cfg['s']=L['s'];x=L['x'];n=len(L['cards']);step=''
    assert n==len(cfg['poses']),(n,len(cfg['poses']))
    for i,(h,p,s) in enumerate(L['cards']):
        src=f'<p class="src">{s}</p>' if s else ''
        if i<n-1:step+=f'<div class="step"><div class="pin"><article class="card{" hero" if i==0 else ""}">{h}{p}{src}</article></div></div>'
        else:
            z=f'<button id="zin" aria-label="{x["zin"]}">+</button><button id="zout" aria-label="{x["zout"]}">−</button>'
            ctl=f'<label class="tl0"><span id="xs"></span><input id="tm" type="range" min="0" max="{len(cfg["x"]["items"])-1}" step="1" value="0" aria-label="{x["time"]}"></label><div id="xb"></div><div class="row"><button id="play" class="pri">{L["s"]["play"]}</button>{z}</div>' if cfg['x']['type']=='months' else f'<div id="chips" class="chips"></div><div id="xb"></div><div class="row">{z}</div>'
            step+=f'<div class="step"><div class="pin"><article class="card x">{h}{ctl}{src}</article></div></div>'
    keys=''.join(f'<div id="key" class="{k}"><ul>'+''.join(f'<li><i style="background:{c}"></i>{t}</li>' for c,t in v)+'</ul></div>' for k,v in L.get('keys',{}).items())
    secs=''.join(f'<section class="b0 wrap"><h2>{h}</h2><p class="lead">{l}</p>{(bars(*b[1:]) if b[0]=="bars" else table(*b[1:]))}<p class="cap">{c}</p></section>' for h,l,b,c in L['sections'])
    rel=''.join(f'<a href="{story.LINKS[lang][k]}" target="_top"><b>{t}</b>{d}</a>' for k,t,d in L['rel'])
    srcs=''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for t,u in L['src'])
    css=open('style.css').read().replace('url(fonts/',f'url({B}fonts/')
    html=f'''<!DOCTYPE html><html lang="{L['lang']}" dir="{L['dir']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{L['title']}</title>
<meta name="description" content="{L['desc']}"><meta property="og:title" content="{L['title']}"><meta property="og:image" content="{B}img/og.jpg"><link rel="icon" href="data:,"><style>{css}</style>{BOOT}</head><body>
<main><section id="show" aria-label="{L['aria']}"><div id="stage"><canvas id="gl" aria-hidden="true"></canvas><div id="tags" aria-hidden="true"></div>
<div id="hud" aria-hidden="true"><b id="h1"></b><span id="h2"></span><small id="h3"></small></div>{keys}
<div class="brand">{L['org']}</div><nav id="rail" aria-label="{L['stations']}">{''.join(f'<button aria-label="{r}"><span>{r}</span></button>' for r in L['rail'])}</nav></div>
<div id="steps">{step}</div><div class="nav"><button id="prev">{L['prev']}</button><span id="cnt" dir="ltr"></span><button id="next">{L['next']}</button></div></section>
<section class="facts"><div class="wrap">{''.join(f'<p><b>{a}</b>{b}</p>' for a,b in L['facts'])}<p class="upd">{L['upd']}</p></div></section>{secs}
<section class="b0 wrap"><h2>{L['relh']}</h2><div class="rel">{rel}</div></section></main>
<footer><div class="wrap two"><div><h2>{L['howh']}</h2><ul class="how">{''.join(f'<li><b>{a}:</b> {b}</li>' for a,b in L['how'])}</ul></div><div><h2>{L['srch']}</h2><ol class="src2">{srcs}</ol><p>{L['maps']}</p></div></div></footer>
<script type="application/json" id="cfg">{json.dumps(cfg,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')}</script><script type="module" src="{B}app.js"></script></body></html>'''
    o='../index.html' if lang=='en' else f'../{lang}/index.html';os.makedirs(os.path.dirname(o),exist_ok=True);open(o,'w').write(html)
if __name__=='__main__':
    for l in sys.argv[1:] or [l for l in('en','ar') if os.path.exists(l+'.py')]:page(l)
    subprocess.run(['node_modules/.bin/esbuild','main.js','--bundle','--minify','--format=esm','--outfile=../app.js','--log-level=warning'],check=True)
