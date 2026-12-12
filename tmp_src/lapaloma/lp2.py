from PIL import Image,ImageDraw,ImageFont
import numpy as np
SRC='/mnt/user-data/outputs/mercadolibre_terrenos_la_paloma/';O='/mnt/user-data/outputs/carrusel_terrenos_la_paloma_v2/'
W,H=1080,1350;FX0,FY0,FX1,FY1=36,36,1044,1192;TOT=10
def M(s,w):
    f=ImageFont.truetype('/home/claude/Montserrat.ttf',s);f.set_variation_by_axes([w]);return f
MED,SEMI,BOLD=500,600,700;BLK='#111111';G='#8A8A8A';LN='#DADADA'
SYM='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def sp(d,x,y,t,f,fill,s,anchor='l'):
    w=sum(d.textlength(c,font=f)+s for c in t)-s
    if anchor=='m': x-=w/2
    if anchor=='r': x-=w
    for c in t: d.text((x,y),c,font=f,fill=fill,anchor='ls');x+=d.textlength(c,font=f)+s
    return w
def cover(im,w,h,fx=0.5,fy=0.5):
    s=max(w/im.width,h/im.height);im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    x=int((im.width-w)*fx);y=int((im.height-h)*fy);return im.crop((x,y,x+w,y+h))
def pie(d,n):
    d.text((36,1267),'2 terrenos · La Paloma',font=M(26,SEMI),fill=BLK,anchor='ls')
    sp(d,36,1296,'CALLEJAS & REIMUNDO',M(16,MED),G,4)
    sp(d,1042,1279,f'{n:02d} / {TOT:02d}',M(24,MED),BLK,2,'r')
def caja(d,ante,frase,y0=1001):
    fa=M(19,SEMI);ff=M(48,800)
    w=max(sp(d,-9999,0,ante,fa,'white',6),d.textlength(frase,font=ff))
    d.rectangle((FX0,y0,FX0+w+80,y0+135),fill=BLK)
    sp(d,FX0+40,y0+42,ante,fa,'#CFCFCF',6);d.text((FX0+40,y0+98),frase,font=ff,fill='white',anchor='ls')
def chip(d,x,y,t):
    f=M(19,SEMI);w=sum(d.textlength(c,font=f)+6 for c in t)-6
    d.rectangle((x,y,x+w+44,y+46),fill=BLK);sp(d,x+22,y+30,t,f,'white',6)
def foto(n,src,ante,frase,fx=0.5,fy=0.5):
    c=Image.new('RGB',(W,H),'white');c.paste(cover(Image.open(SRC+src).convert('RGB'),FX1-FX0,FY1-FY0,fx,fy),(FX0,FY0))
    d=ImageDraw.Draw(c);caja(d,ante,frase);pie(d,n);c.save(O+f'{n:02d}.jpg',quality=94)
def grad(im,top=0.0,bot=0.0,start=0.45):
    a=np.asarray(im).astype(np.float32);h=a.shape[0];y=np.arange(h)/h
    g=np.clip((y-start)/(1-start),0,1)**1.2*bot+np.clip((0.32-y)/0.32,0,1)**1.4*top
    return Image.fromarray((a*(1-g[:,None,None])).clip(0,255).astype(np.uint8))

# 01 PORTADA
from PIL import ImageFilter
def ttext(base,xy,t,f,fill='white',anchor='ls',ext=0,sh=(0,8),blur=14,alpha=150,spacing=None):
    W_,H_=base.size
    m=Image.new('L',(W_,H_),0);md=ImageDraw.Draw(m)
    if spacing is None: md.text(xy,t,font=f,fill=255,anchor=anchor)
    else: sp(md,xy[0],xy[1],t,f,255,spacing,anchor[0])
    # sombra suave
    shm=m.filter(ImageFilter.GaussianBlur(blur)).point(lambda v:v*alpha//255)
    shm=Image.fromarray(np.roll(np.roll(np.asarray(shm),sh[1],0),sh[0],1))
    base.paste(Image.new('RGB',(W_,H_),(0,0,0)),(0,0),shm)
    # extrusión 3D
    for k in range(ext,0,-1):
        mk=Image.fromarray(np.roll(np.roll(np.asarray(m),k,0),k//2,1))
        g=int(40+ (ext-k)*6)
        base.paste(Image.new('RGB',(W_,H_),(g,g,g)),(0,0),mk)
    base.paste(Image.new('RGB',(W_,H_),fill),(0,0),m)
ph=cover(Image.open(SRC+'01_cabanas_terreno2.jpg').convert('RGB'),W,H,0.42,0.5)
ph=grad(ph,top=0.6,bot=0.9,start=0.48)
ttext(ph,(W/2,172),'2 TERRENOS · 630 m² C/U',M(26,SEMI),anchor='ms',spacing=8,blur=6,sh=(0,3),alpha=170)
s=150
while M(s+2,800).getlength('LA PALOMA')<960: s+=2
ttext(ph,(W/2,250+s*0.73),'LA PALOMA',M(s,800),anchor='ms',ext=9,sh=(4,18),blur=22,alpha=190)
ttext(ph,(64,1010),'A 8 min de',M(62,800),ext=4,sh=(0,8),blur=12,alpha=170)
ttext(ph,(64,1082),'Playa La Aguada',M(62,800),ext=4,sh=(0,8),blur=12,alpha=170)
ttext(ph,(64,1136),'Uno con 2 cabañas · Otro baldío · Juntos o por separado',M(25,SEMI),fill='#F0F0F0',blur=5,sh=(0,2),alpha=200)
d=ImageDraw.Draw(ph)
fpd=M(22,SEMI);fp=M(54,800);t='U$S 20.000';tw=fp.getlength(t)
bx=Image.new('L',(W,H),0);ImageDraw.Draw(bx).rectangle((64,1180,64+tw+64,1290),fill=255)
ph.paste((0,0,0),(0,0),bx.filter(ImageFilter.GaussianBlur(12)).point(lambda v:v*140//255).transform((W,H),Image.AFFINE,(1,0,-4,0,1,-8)))
d.rectangle((64,1180,64+tw+64,1290),fill='white')
sp(d,96,1214,'DESDE',fpd,'#6A6A6A',4);d.text((96,1272),t,font=fp,fill=BLK,anchor='ls')
ttext(ph,(1016,1250),'CALLEJAS & REIMUNDO',M(24,BOLD),anchor='rs',blur=5,sh=(0,2),alpha=200)
sp(d,1016,1272,'NEGOCIOS INMOBILIARIOS',M(11,MED),'#DDDDDD',5,'r')
ph.save(O+'01.jpg',quality=94)

foto(2,'02_los_dos_terrenos.jpg','LOS DOS TERRENOS','Uno junto al otro')
foto(3,'03_terreno1_baldio.jpg','TERRENO 1 · BALDÍO','630 m² listos para construir')
foto(4,'05_terreno2.jpg','TERRENO 2 · CON 2 CABAÑAS','630 m² con dos cabañas')
foto(5,'06_terreno2_cabanas.jpg','TERRENO 2','Dos cabañas construidas',0.45)
# 06 cabañas doble
c=Image.new('RGB',(W,H),'white')
c.paste(cover(Image.open(SRC+'07_cabana1.jpg').convert('RGB'),1008,569,0.5,0.55),(36,36))
c.paste(cover(Image.open(SRC+'08_cabana2.jpg').convert('RGB'),1008,569,0.5,0.55),(36,623))
d=ImageDraw.Draw(c);chip(d,36,64,'CABAÑA 1');chip(d,36,651,'CABAÑA 2');pie(d,6);c.save(O+'06.jpg',quality=94)
foto(7,'09_terreno2_fondo.jpg','TERRENO 2 · EL FONDO','Espacio verde con árboles')
# 08 UBICACIÓN
c=Image.new('RGB',(W,H),'white')
c.paste(cover(Image.open(SRC+'11_ubicacion.jpg').convert('RGB'),1008,677),(36,36))
c.paste(cover(Image.open(SRC+'10_vista_general.jpg').convert('RGB'),1008,497,0.5,0.6),(36,695))
d=ImageDraw.Draw(c);chip(d,36,64,'UBICACIÓN');chip(d,36,723,'LA ZONA')
caja(d,'CALLE THOMAS · LA PALOMA','A 8 min de Playa La Aguada',y0=1001)
pie(d,8);c.save(O+'08.jpg',quality=94)
# 09 FICHA
c=Image.new('RGB',(W,H),'white');d=ImageDraw.Draw(c);L,R=96,984;mid=540
d.rectangle((FX0,FY0,FX1,FY1),fill='#F4F4F2')
sp(d,L,118,'FICHA',M(20,MED),G,7)
d.text((L,186),'2 terrenos en La Paloma',font=M(54,BOLD),fill=BLK,anchor='ls')
d.text((L,232),'Calle Thomas · uno junto al otro · a 8 min de la playa',font=M(24,MED),fill='#5A5A5A',anchor='ls')
top=280;rh=168
st=[('TERRENO 1 · BALDÍO','U$S 20.000'),('TERRENO 2 · 2 CABAÑAS','U$S 27.000'),('SUPERFICIE C/U','630 m²'),('MEDIDAS C/U','17 × 37 m')]
for r in range(3): d.line((L,top+r*rh,R,top+r*rh),fill=LN,width=2)
d.line((mid,top+20,mid,top+2*rh-20),fill=LN,width=2)
for i,(k,v) in enumerate(st):
    x=L if i%2==0 else mid+40;y=top+(i//2)*rh
    sp(d,x,y+56,k,M(19,MED),G,4)
    d.text((x,y+134),v,font=M(58,SEMI),fill=BLK,anchor='ls')
y=top+2*rh+64
sp(d,L,y,'CONDICIONES',M(19,MED),G,5)
def check(x,yb):
    cy=yb-9;d.ellipse((x,cy-13,x+26,cy+13),fill=BLK);d.line((x+7,cy,x+12,cy+5,x+20,cy-5),fill='white',width=3)
items=[('Papeles al día','Juntos o por separado','Uno junto al otro'),('Ofertas con financiación','Calle Thomas','Honorarios 3% + IVA')]
for col,its in enumerate(items):
    x=L if col==0 else mid+40
    for j,t in enumerate(its):
        yb=y+58+j*52;check(x,yb);d.text((x+40,yb),t,font=M(25,MED),fill=BLK,anchor='ls')
b0=1028;d.rectangle((FX0,b0,FX1,FY1),fill=BLK)
sp(d,L,b0+52,'LOS DOS JUNTOS',M(18,MED),'#BDBDBD',5)
d.text((L,b0+124),'U$S 47.000',font=M(64,SEMI),fill='white',anchor='ls')
d.text((R,b0+82),'Se escuchan ofertas',font=M(22,MED),fill='#CFCFCF',anchor='rs')
d.text((R,b0+116),'Desde U$S 20.000 c/u',font=M(22,MED),fill='#9A9A9A',anchor='rs')
pie(d,9);c.save(O+'09.jpg',quality=94)
# 10 CIERRE
c=Image.new('RGB',(W,H),'white');d=ImageDraw.Draw(c);d.rectangle((FX0,FY0,FX1,FY1),fill=BLK)
d.text((W/2,452),'CALLEJAS & REIMUNDO',font=M(44,SEMI),fill='#EDEDED',anchor='ms')
sp(d,W/2,488,'NEGOCIOS INMOBILIARIOS',M(19,MED),'#DDDDDD',9,'m')
d.line((500,564,580,564),fill='white',width=3)
sp(d,W/2,648,'COORDINÁ TU VISITA',M(24,SEMI),'#BDBDBD',8,'m')
d.text((W/2,780),'098 981 785',font=M(104,BOLD),fill='white',anchor='ms')
d.text((W/2,840),'WhatsApp o llamada',font=M(26,MED),fill='#CFCFCF',anchor='ms')
sp(d,W/2,1132,'cyrnegociosinmobiliarios.com',M(22,MED),'#9A9A9A',3,'m')
pie(d,10);c.save(O+'10.jpg',quality=94)
print('ok')
