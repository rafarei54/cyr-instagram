# Uso: python3 tools/render_ads.py ads/NOMBRE/ad.json -> ads/NOMBRE/01.jpg... (1080x1080, carrusel de Meta Ads)
import json,sys,os,subprocess
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C=json.load(open(sys.argv[1]));OUT=os.path.dirname(os.path.abspath(sys.argv[1]))
INK='#111111';PAP='#F3F1EC';CEL='#8EC5E8';TER='#C8553D';GR='#6B6B6B'
F=f"""<style>@font-face{{font-family:AB;src:url(file://{R}/fonts/ArchivoBlack.woff2)}}@font-face{{font-family:M;src:url(file://{R}/fonts/Montserrat.woff2);font-weight:100 900}}
body{{margin:0}}.s{{position:relative;width:1080px;height:1080px;overflow:hidden;font-family:M}}
.h{{font-family:AB;line-height:1.02;letter-spacing:-1px}}.mk{{white-space:nowrap;padding:0 10px}}.cel{{background:{CEL};color:{INK}}}.ter{{background:{TER};color:#fff}}</style>"""
T=len(C['tarjetas'])
def brand(dark,n):
    dots=''.join(f'<div style="width:{40 if i==n else 12}px;height:12px;border-radius:6px;background:{(TER if i==n else ("#555" if dark else "#CFCBC2"))}"></div>' for i in range(1,T+1))
    return (f'<div style="position:absolute;left:70px;right:70px;bottom:56px;display:flex;justify-content:space-between;align-items:center"><div style="display:flex;gap:9px">{dots}</div>'
            f'<div style="text-align:right"><div style="font-weight:800;font-size:22px;letter-spacing:2px;color:{"#fff" if dark else INK}">CALLEJAS &amp; REIMUNDO</div>'
            f'<div style="font-weight:500;font-size:12px;letter-spacing:6px;color:{"#B8B4AC" if dark else GR};margin-top:4px">NEGOCIOS INMOBILIARIOS</div></div></div>')
def foto(t):
    p=os.path.join(OUT,t['foto']);return f'<img src="file://{p}" style="position:absolute;inset:0;width:1080px;height:1080px;object-fit:cover;object-position:{t.get("pos","50% 50%")}">'
S=[]
for n,t in enumerate(C['tarjetas'],1):
    k=t['tipo']
    if k=='foto':  # foto a pantalla completa con titulo abajo
        h=foto(t)+f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(17,17,17,.35) 0%,rgba(17,17,17,0) 25%,rgba(17,17,17,0) 40%,rgba(17,17,17,.9) 72%,#111 100%)"></div>'
        if t.get('chip'): h+=f'<div style="position:absolute;left:70px;top:64px;background:{TER};color:#fff;font-weight:800;font-size:20px;letter-spacing:5px;padding:10px 16px 9px">{t["chip"]}</div>'
        h+=f'<div class="h" style="position:absolute;left:70px;right:70px;bottom:{250 if t.get("bajada") else 170}px;color:#fff;font-size:{t.get("size",82)}px">{t["titulo"]}</div>'
        if t.get('bajada'): h+=f'<div style="position:absolute;left:70px;right:120px;bottom:150px;color:#E6E3DC;font-weight:600;font-size:30px;line-height:1.35">{t["bajada"]}</div>'
        S.append(f'<div class="s" style="background:{INK}">{h}{brand(True,n)}</div>')
    elif k=='texto':  # tarjeta de texto clara u oscura, con numero opcional
        d=t.get('oscura',False);bg,fg=(INK,'#fff') if d else (PAP,INK)
        h=''
        if t.get('num'): h+=f'<div style="position:absolute;left:70px;top:90px;font-family:AB;font-size:150px;line-height:1;color:{TER}">{t["num"]}</div>'
        top=290 if t.get('num') else 150
        h+=f'<div class="h" style="position:absolute;left:70px;right:70px;top:{top}px;font-size:{t.get("size",70)}px">{t["titulo"]}</div>'
        if t.get('texto'): h+=f'<div style="position:absolute;left:70px;right:90px;top:{t.get("texto_top",640)}px;font-weight:500;font-size:34px;line-height:1.45;color:{"#CFCBC2" if d else "#2B2B2B"}">{t["texto"]}</div>'
        S.append(f'<div class="s" style="background:{bg};color:{fg}">{h}{brand(d,n)}</div>')
    elif k=='mitad':  # foto arriba, texto abajo
        p=os.path.join(OUT,t['foto'])
        h=f'<img src="file://{p}" style="position:absolute;left:0;top:0;width:1080px;height:520px;object-fit:cover;object-position:{t.get("pos","50% 50%")}">'
        h+=f'<div class="h" style="position:absolute;left:70px;right:70px;top:570px;font-size:{t.get("size",60)}px">{t["titulo"]}</div>'
        if t.get('texto'): h+=f'<div style="position:absolute;left:70px;right:90px;top:{t.get("texto_top",770)}px;font-weight:500;font-size:30px;line-height:1.45;color:#2B2B2B">{t["texto"]}</div>'
        S.append(f'<div class="s" style="background:{PAP};color:{INK}">{h}{brand(False,n)}</div>')
    elif k=='lista':
        h=f'<div class="h" style="position:absolute;left:70px;right:70px;top:110px;font-size:{t.get("size",62)}px">{t["titulo"]}</div><div style="position:absolute;left:70px;right:70px;top:{t.get("lista_top",360)}px;display:flex;flex-direction:column;gap:26px">'
        h+=''.join(f'<div style="display:flex;gap:24px;align-items:flex-start"><div style="flex:none;width:60px;height:60px;background:{TER};color:#fff;font-family:AB;font-size:32px;display:flex;align-items:center;justify-content:center">{i}</div><div style="font-weight:700;font-size:34px;line-height:1.3;padding-top:8px">{x}</div></div>' for i,x in enumerate(t['items'],1))+'</div>'
        S.append(f'<div class="s" style="background:{PAP};color:{INK}">{h}{brand(False,n)}</div>')
    elif k=='cta':
        h=''
        if t.get('foto'):  # foto arriba que se funde en el fondo oscuro
            p=os.path.join(OUT,t['foto']);fh=t.get('foto_h',500)
            h+=f'<img src="file://{p}" style="position:absolute;left:0;top:0;width:1080px;height:{fh}px;object-fit:cover;object-position:{t.get("pos","50% 50%")}">'
            h+=f'<div style="position:absolute;left:0;top:{fh-160}px;width:1080px;height:161px;background:linear-gradient(180deg,rgba(17,17,17,0),#111)"></div>'
        h+=f'<div class="h" style="position:absolute;left:70px;right:70px;top:{t.get("titulo_top",170)}px;color:#fff;font-size:{t.get("size",88)}px">{t["titulo"]}</div>'
        h+=f'<div style="position:absolute;left:70px;right:90px;top:{t.get("texto_top",560)}px;font-weight:500;font-size:34px;line-height:1.45;color:#CFCBC2">{t["texto"]}</div>'
        h+=f'<div style="position:absolute;left:70px;top:{t.get("boton_top",760)}px;background:{CEL};color:{INK};font-weight:800;font-size:30px;letter-spacing:3px;padding:20px 30px 18px">{t["boton"]} →</div>'
        S.append(f'<div class="s" style="background:{INK}">{h}{brand(True,n)}</div>')
for i,hh in enumerate(S,1): open(f'/tmp/_a{i}.html','w').write('<html><head>'+F+'</head><body>'+hh+'</body></html>')
js="const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1080}});for(let i=1;i<=%d;i++){await p.goto('file:///tmp/_a'+i+'.html');await p.waitForTimeout(400);await p.screenshot({path:'/tmp/_a'+i+'.png'});}await b.close();})();"%len(S)
try:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1080})
        for i in range(1,len(S)+1): pg.goto(f'file:///tmp/_a{i}.html');pg.wait_for_timeout(400);pg.screenshot(path=f'/tmp/_a{i}.png')
        b.close()
except ImportError:
    open('/tmp/_shot.js','w').write(js)
    subprocess.run(['node','/tmp/_shot.js'],check=True,env={**os.environ,'NODE_PATH':subprocess.run(['npm','root','-g'],capture_output=True,text=True).stdout.strip()})
for i in range(1,len(S)+1): Image.open(f'/tmp/_a{i}.png').convert('RGB').save(f'{OUT}/{i:02d}.jpg',quality=90)
print('ok',OUT,len(S))
