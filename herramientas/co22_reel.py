# Reel vertical 1080x1920 · Costanera de Asunción contra el pronóstico del río Paraguay
# Corte esquemático animado + voz "Nico" (dos tandas) + subtítulos quemados
import sys, os, subprocess, math, textwrap
sys.path.insert(0,'/home/claude/chart')
from reel_lib import *
from PIL import Image, ImageDraw

FR=((213,43,30),(255,255,255),(0,56,168))
OUT='/home/claude/reel22/'
os.makedirs(OUT+'audio',exist_ok=True)
FPS=30
WATER=(46,125,181); WATER2=(70,150,205); EARTH=(120,104,84); CROWN=(200,190,170); OR=(240,170,60)

def dur(p):
    r=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True)
    return float(r.stdout.strip())
A1=OUT+'audio/t1.mp3'; A2=OUT+'audio/t2.mp3'
D1=dur(A1) if os.path.exists(A1) else 27.0
D2=dur(A2) if os.path.exists(A2) else 25.0
GAP=0.35; TAIL=1.6

P1=['El río Paraguay ya está en 8,50 metros en Asunción.',
    'En 1983 llegó a 9,01 m: el récord histórico.',
    'La Costanera se construyó a cota 64, alrededor de 9,90 m en la escala del puerto: menos de un metro por encima de aquel récord.',
    'El pronóstico oficial para el 28 de diciembre es 9,95 m.',
    'Es decir: el agua, al ras del borde.']
P2=['Y si llueve más, el escenario alto llega a 10,83 m.',
    'Pero el agua no espera al borde: ya entra por los desagües y por los bajos.',
    'Si tu estación está en Concepción, Pilar, Alberdi, Villeta o en cualquier ciudad sobre el río, verificá hoy la cota de tu terreno contra los récords históricos y el pronóstico.',
    'Y revisá tanques, tableros y stock.',
    'Nota completa en energiaslatam.com']
def split(sents,total,start):
    n=[len(s)+12 for s in sents]; T=sum(n); out=[]; a=start
    for s,k in zip(sents,n):
        d=total*k/T; out.append((a,a+d,s)); a+=d
    return out
# tanda 1: cortes medidos con silencedetect sobre el mp3 real
B1=[0.0,4.06,11.0,20.8,26.35,D1]
SEG=[(B1[k],B1[k+1],s) for k,s in enumerate(P1)]
B2=[0.0,4.65,9.65,20.98,23.96,D2]
SEG+=[(D1+GAP+B2[k],D1+GAP+B2[k+1],s) for k,s in enumerate(P2)]
TOTAL=D1+GAP+D2+TAIL

# escala vertical: metros en la escala del puerto -> pixeles
Y0,Y1=1290,400; M0,M1=6.5,11.3
def Y(m): return Y0-(m-M0)/(M1-M0)*(Y0-Y1)
CROWN_M=9.93; GROUND_M=7.6; OVER=10.0

def seg_at(t):
    for i,(a,b,s) in enumerate(SEG):
        if t<b: return i,max(0.0,(t-a)/(b-a))
    return len(SEG)-1,1.0
def lerp(a,b,u): return a+(b-a)*ease(max(0,min(1,u)))

def level(i,u):
    if i==0: return lerp(7.2,8.50,u*1.4)
    if i in (1,2): return 8.50
    if i==3: return lerp(8.50,9.95,u*1.3)
    if i==4: return 9.95
    if i==5: return lerp(9.95,10.83,u*1.6) if u<0.7 else lerp(10.83,9.95,(u-0.7)/0.3)
    return 9.95
def behind(i,u):
    if i==5 and u<0.85: return max(GROUND_M, level(i,u)) if level(i,u)>OVER else GROUND_M
    if i>=6: return lerp(GROUND_M,8.05,u*1.5) if i==6 else 8.05
    return GROUND_M

TITLES={0:('HOY','8,50 METROS',W),1:('RÉCORD DE 1983','9,01 METROS',OR),2:('BORDE DE LA COSTANERA','≈ 9,90 METROS',CROWN),
        3:('PRONÓSTICO 28/12','9,95 METROS',G),4:('PRONÓSTICO 28/12','AL RAS DEL BORDE',G),5:('ESCENARIO ALTO','10,83 METROS',RD),
        6:('ANTES DEL BORDE','ENTRA POR DESAGÜES',WATER2),7:('CIUDADES SOBRE EL RÍO','VERIFICÁ TU COTA',G),
        8:('EN TU ESTACIÓN','REVISÁ HOY',G),9:('NOTA COMPLETA','ENERGIASLATAM.COM',G)}

def dline(d,y,c,w=3,dash=18,x0=170,x1=1020):
    x=x0
    while x<x1: d.line([(x,y),(min(x+dash,x1),y)],fill=c,width=w); x+=dash*2

def wrap(s,n=38):
    return '|'.join(textwrap.wrap(s,n))

def frame(t):
    i,u=seg_at(t)
    f=Frame(FR); d=f.d
    f.t(60,60,'RÍO PARAGUAY · ASUNCIÓN',BC(40),G)
    k,big,c=TITLES[i]
    f.t(60,120,k,BBo(38),M); f.t(56,170,big,BB(128),c)
    # agua del río (lado izquierdo, hasta el talud)
    L=level(i,u); B=behind(i,u)
    xr0,xr1=170,560
    # cuerpo de la Costanera (trapecio)
    yc=Y(CROWN_M); yb=Y(M0)
    poly=[(520,yb),(600,yc),(700,yc),(780,yb)]
    # barrio detrás, suelo bajo
    d.rectangle([780,Y(GROUND_M),1020,yb],fill=(70,62,52))
    for hx in (810,900,960):
        d.rectangle([hx,Y(GROUND_M)-60,hx+50,Y(GROUND_M)],fill=(150,160,175))
        d.polygon([(hx-6,Y(GROUND_M)-60),(hx+25,Y(GROUND_M)-90),(hx+56,Y(GROUND_M)-60)],fill=(190,80,70))
    # agua detrás
    if B>GROUND_M+0.01:
        d.rectangle([780,Y(B),1020,Y(GROUND_M)],fill=WATER2)
    # agua del río
    d.rectangle([xr0,Y(L),600 if L<=OVER else 1020,yb],fill=WATER)
    d.polygon(poly,fill=EARTH)
    d.rectangle([600,yc-6,700,yc],fill=CROWN)
    if L>OVER:
        d.rectangle([600,Y(L),1020,yc],fill=WATER)
        d.rectangle([780,Y(L),1020,Y(GROUND_M)],fill=WATER)
    # caño de desagüe y flechas (desde el segmento 6)
    if i>=6:
        py=Y(7.0)
        d.rectangle([560,py-10,800,py+10],fill=(60,70,80))
        if i==6:
            for kx in range(3):
                ax=600+((t*120+kx*80)%200)
                d.polygon([(ax,py-8),(ax+22,py),(ax,py+8)],fill=W)
    # escala izquierda
    for m in range(7,12):
        y=Y(m); d.line([(150,y),(170,y)],fill=M,width=3); f.t(140,y,f'{m} m',BS(28),M,'rm')
    d.line([(170,Y1-10),(170,yb)],fill=M,width=2)
    # líneas de referencia
    dline(d,Y(7.49),RD,2); f.t(190,Y(7.49)-8,'DESASTRE 7,49 m',BBo(26),(255,120,120),'lb')
    if i>=1:
        dline(d,Y(9.01),OR,4); f.t(1020,Y(9.01)-8,'RÉCORD 1983: 9,01 m',BBo(30),OR,'rb')
    if i>=2:
        f.t(1020,yc-14,'COSTANERA ≈ 9,90 m',BBo(30),CROWN,'rb')
        if i==2:
            x=640; d.line([(x,Y(9.01)),(x,yc)],fill=W,width=4)
            f.t(x+14,(Y(9.01)+yc)/2,'< 1 m',BBo(34),W,'lm')
    if i>=5:
        a=Y(10.83); b=Y(9.57)
        ov=Image.new('RGBA',(1080,1920),(0,0,0,0)); od=ImageDraw.Draw(ov)
        od.rectangle([170,a,1020,b],fill=(118,196,110,55)); f.im.paste(ov,(0,0),ov); d=f.d
        f.t(190,a-10,'RANGO DEL PRONÓSTICO: 9,57 A 10,83 m',BS(26),G,'lb')
    # pastilla con el nivel del agua
    yl=Y(L); f.rb(190,yl+14,200,56,(10,22,42),12); f.t(290,yl+42,f'{nf(L,2)} m',BBo(36),W,'mm')
    f.t(60,1318,'Esquema, no a escala horizontal. Alturas en la escala del puerto de Asunción (cero: 54,04 msnm).',BS(22),M)
    # tarjetas finales
    if i==7:
        f.rb(80,560,920,700,CARD,24)
        f.t(130,610,'¿TU ESTACIÓN ESTÁ CERCA DEL RÍO?',BB(58),W)
        rows=[('Concepción','9,30 m el 21/12 · pronóstico 9,79 m'),('Alberdi','pronóstico 10,53 m'),('Pilar','récord 1983: más de 10,05 m'),('Villeta, Asunción y costa','compará con 1983 y el pronóstico')]
        for r,(a1,b1) in enumerate(rows):
            y=720+r*120; f.t(130,y,a1,BBo(44),G); f.t(130,y+52,b1,BS(32),W)
    if i==8:
        f.rb(80,560,920,640,CARD,24)
        f.t(130,610,'REVISÁ HOY',BB(64),W)
        for r,l in enumerate(['La cota de tu terreno','Tapas, cámaras y agua de fondo','Tableros y surtidores','Stock para las fiestas']):
            y=730+r*110; f.rb(130,y,46,46,G,10); f.t(200,y+23,l,BBo(42),W,'lm')
    if i==9:
        f.rb(80,640,920,420,CARD,24)
        f.t(540,740,'LEÉ LA NOTA COMPLETA',BB(70),W,'ma')
        f.t(540,860,'energiaslatam.com',BBo(56),G,'ma')
        f.t(540,960,'Link en la bio',BBo(36),M,'ma')
    f.sub(wrap(SEG[i][2]))
    f.foot()
    return f.im

if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='test':
        for k,(a,b,s) in enumerate(SEG):
            frame((a+b)/2+0.01).save(OUT+f'test{k}.jpg',quality=85)
        print('TOTAL',round(TOTAL,2)); sys.exit()
    vid=OUT+'video.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-',
        '-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',vid+'.tmp.mp4'],stdin=subprocess.PIPE)
    n=int(TOTAL*FPS)
    for k in range(n): p.stdin.write(frame(k/FPS).tobytes())
    p.stdin.close(); p.wait(); os.replace(vid+'.tmp.mp4',vid)
    print('video',n,'frames')
