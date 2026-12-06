# Uso: python3 tools/render.py casos/NN/caso.json  -> genera casos/NN/01.jpg ... 08.jpg (1080x1350)
import json,sys,os
try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright=None
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C=json.load(open(sys.argv[1]));OUT=os.path.dirname(os.path.abspath(sys.argv[1]))
INK='#111111';PAP='#F3F1EC';CEL='#8EC5E8';TER='#C8553D';GR='#6B6B6B'
F=f"""<style>@font-face{{font-family:AB;src:url(file://{R}/fonts/ArchivoBlack.woff2)}}@font-face{{font-family:M;src:url(file://{R}/fonts/Montserrat.woff2);font-weight:100 900}}
body{{margin:0}}.s{{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:M}}
.h{{font-family:AB;line-height:1.02;letter-spacing:-1px}}.b{{font-weight:500;font-size:36px;line-height:1.45}}
.mk{{white-space:nowrap;padding:0 10px}}.cel{{background:{CEL};color:{INK}}}.ter{{background:{TER};color:#fff}}</style>"""
N=C['numero'];T=8
FOT=C.get('fotos',{})
def fimg(k,top,h,pos='50% 50%'):
    p=os.path.join(OUT,FOT[k]['archivo']);pos=FOT[k].get('pos',pos)
    return f'<img src="file://{p}" style="position:absolute;left:0;top:{top}px;width:1080px;height:{h}px;object-fit:cover;object-position:{pos}">'
def frame(bg,fg,n,inner,dark=False):
    dots=''.join(f'<div style="width:{46 if i==n else 14}px;height:14px;border-radius:7px;background:{(TER if i==n else ("#555" if dark else "#CFCBC2"))}"></div>' for i in range(1,T+1))
    return (f'<div class="s" style="background:{bg};color:{fg}">'+inner+f'<div style="position:absolute;left:80px;top:72px;display:flex;align-items:center;gap:14px">'
      f'<div style="background:{TER};color:#fff;font-weight:800;font-size:20px;letter-spacing:5px;padding:10px 16px 9px">HISTORIAS DE LA INMO</div>'
      f'<div style="background:{INK};color:#fff;font-weight:700;font-size:20px;letter-spacing:5px;padding:10px 14px 9px">CASO {N}</div></div>'
      f'<div style="position:absolute;left:80px;right:80px;bottom:70px;display:flex;justify-content:space-between;align-items:center"><div style="display:flex;gap:10px">{dots}</div>'
      f'<div style="font-weight:800;font-size:20px;letter-spacing:3px;color:{CEL if dark else INK}">CALLEJAS &amp; REIMUNDO</div></div></div>')
def story(n,s):
    d=s.get('oscura',False);bg,fg=(INK,'#fff') if d else (PAP,INK)
    if str(n) in FOT:
        return frame(bg,fg,n,fimg(str(n),0,600)+f'''<div style="position:absolute;left:80px;top:72px;width:10px;height:10px"></div>
<div class="h" style="position:absolute;left:80px;top:650px;width:920px;font-size:62px">{s['titulo']}</div>
<div class="b" style="position:absolute;left:80px;top:850px;width:900px;font-size:32px;color:{'#CFCBC2' if d else '#2B2B2B'}">{s['texto']}</div>
<div style="position:absolute;left:80px;top:1070px;border-left:10px solid {TER};padding:6px 0 6px 26px;width:860px;font-weight:800;font-size:34px;line-height:1.3">{s['remate']}</div>''',d)
    return frame(bg,fg,n,f'''<div class="h" style="position:absolute;left:80px;top:230px;width:920px;font-size:76px">{s['titulo']}</div>
<div class="b" style="position:absolute;left:80px;top:640px;width:900px;color:{'#CFCBC2' if d else '#2B2B2B'}">{s['texto']}</div>
<div style="position:absolute;left:80px;top:1000px;border-left:10px solid {TER};padding:6px 0 6px 26px;width:860px;font-weight:800;font-size:38px;line-height:1.3">{s['remate']}</div>''',d)
S=[]
if '1' in FOT:
    S.append(frame(INK,'#fff',1,fimg('1',0,1350)+f'''<div style="position:absolute;left:0;top:0;width:1080px;height:1350px;background:linear-gradient(180deg,rgba(17,17,17,.55) 0%,rgba(17,17,17,0) 22%,rgba(17,17,17,0) 38%,rgba(17,17,17,.92) 62%,#111 100%)"></div>
<div class="h" style="position:absolute;left:80px;bottom:420px;width:920px;font-size:{C.get('gancho_size_foto',96)}px">{C['gancho']}</div>
<div class="b" style="position:absolute;left:80px;top:960px;width:860px;font-size:32px;color:#E6E3DC">{C['bajada']}</div>
<div style="position:absolute;right:80px;top:1130px;background:#fff;color:{INK};font-weight:800;font-size:22px;letter-spacing:5px;padding:12px 18px 11px">DESLIZÁ →</div>
<div style="position:absolute;left:80px;top:1200px;font-weight:500;font-size:18px;color:#A8A49C">Caso ilustrativo, basado en situaciones frecuentes. Imágenes generadas con IA.</div>''',True))
else: S.append(frame(INK,'#fff',1,f'''<div class="h" style="position:absolute;left:80px;top:300px;width:920px;font-size:{C.get('gancho_size',118)}px">{C['gancho']}</div>
<div class="b" style="position:absolute;left:80px;top:860px;width:860px;color:#CFCBC2">{C['bajada']}</div>
<div style="position:absolute;right:80px;top:1080px;background:#fff;color:{INK};font-weight:800;font-size:22px;letter-spacing:5px;padding:12px 18px 11px">DESLIZÁ →</div>
<div style="position:absolute;left:80px;top:1190px;font-weight:500;font-size:18px;color:#8A867E">Caso ilustrativo, basado en situaciones frecuentes.</div>''',True))
h=C['historia']  # 5 placas: 4 tipo story y 1 cita (indice 2)
S.append(story(2,h[0]));S.append(story(3,h[1]))
S.append(frame(INK,'#fff',4,f'''<div class="h" style="position:absolute;left:80px;top:330px;width:920px;font-size:{h[2].get('size',104)}px;color:{CEL}">{h[2]['cita']}</div>
<div class="b" style="position:absolute;left:80px;top:800px;width:880px;color:#CFCBC2">{h[2]['texto']}</div>''',True))
S.append(story(5,h[3]));S.append(story(6,h[4]))
L=C['checklist']
ph7='7' in FOT
S.append(frame(PAP,INK,7,(fimg('7',0,470) if ph7 else '')+f'<div class="h" style="position:absolute;left:80px;top:{510 if ph7 else 220}px;width:920px;font-size:{56 if ph7 else 70}px">{L["titulo"]}</div><div style="position:absolute;left:80px;top:{720 if ph7 else 520}px;width:920px;display:flex;flex-direction:column;gap:22px">'+''.join(f'<div style="display:flex;gap:24px;align-items:flex-start"><div style="flex:none;width:62px;height:62px;background:{TER};color:#fff;font-family:AB;font-size:34px;display:flex;align-items:center;justify-content:center">{i}</div><div style="font-weight:700;font-size:{32 if ph7 else 36}px;line-height:1.3;padding-top:8px">{t}</div></div>' for i,t in enumerate(L['items'],1))+'</div>'))
K=C['cierre']
S.append(frame(INK,'#fff',8,f'''<div class="h" style="position:absolute;left:80px;top:280px;width:920px;font-size:92px">{K['titulo']}</div>
<div class="b" style="position:absolute;left:80px;top:640px;width:880px;color:#CFCBC2">{K['texto']}</div>
<div style="position:absolute;left:80px;top:830px;font-family:AB;font-size:104px">098 981 785</div>
<div style="position:absolute;left:80px;top:990px;background:{TER};color:#fff;font-weight:800;font-size:24px;letter-spacing:4px;padding:12px 18px 11px">GUARDALO PARA CUANDO LO NECESITES</div>''',True))
if sync_playwright:
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1350})
        for i,hh in enumerate(S,1):
            open('/tmp/_c.html','w').write('<html><head>'+F+'</head><body>'+hh+'</body></html>');pg.goto('file:///tmp/_c.html');pg.wait_for_timeout(400)
            pg.screenshot(path='/tmp/_c.png');Image.open('/tmp/_c.png').convert('RGB').save(f'{OUT}/{i:02d}.jpg',quality=90)
        b.close()
else:  # sin playwright de Python: usa el de Node (sandbox de Higgsfield)
    import subprocess
    for i,hh in enumerate(S,1): open(f'/tmp/_c{i}.html','w').write('<html><head>'+F+'</head><body>'+hh+'</body></html>')
    js="const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});for(let i=1;i<=8;i++){await p.goto('file:///tmp/_c'+i+'.html');await p.waitForTimeout(400);await p.screenshot({path:'/tmp/_c'+i+'.png'});}await b.close();})();"
    open('/tmp/_shot.js','w').write(js)
    subprocess.run(['node','/tmp/_shot.js'],check=True,env={**os.environ,'NODE_PATH':subprocess.run(['npm','root','-g'],capture_output=True,text=True).stdout.strip()})
    for i in range(1,9): Image.open(f'/tmp/_c{i}.png').convert('RGB').save(f'{OUT}/{i:02d}.jpg',quality=90)
print('ok',OUT)
