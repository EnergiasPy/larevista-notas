# Reel vertical "recorrido por el mapa": la cámara viaja país por país, con contador animado.
# Mapa: Natural Earth (dominio público) vía world-atlas. Uso: python3 mapa_reel.py [hoja]
import sys, json, math, subprocess, os
sys.path.insert(0,'/home/claude/chart')
from reel_lib import *
import skia, numpy as np
OUT='/home/claude/mapa23/'; FPS=30; WI,HE=1080,1920
T=json.load(open(OUT+'countries-50m.json')); sx,sy=T['transform']['scale']; tx,ty=T['transform']['translate']
arcs=[]
for a in T['arcs']:
    x=y=0; p=[]
    for dx,dy in a: x+=dx; y+=dy; p.append((x*sx+tx,y*sy+ty))
    arcs.append(p)
def ring(r):
    o=[]
    for i in r:
        a=arcs[i] if i>=0 else arcs[~i][::-1]; o+=a if not o else a[1:]
    return o
def merc(lo,la):
    la=max(-80,min(80,la)); return lo, -math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)))
PATH={}
for g in T['objects']['countries']['geometries']:
    if g['type'] not in('Polygon','MultiPolygon'): continue
    polys=[g['arcs']] if g['type']=='Polygon' else g['arcs']; p=skia.Path(); ok=False
    for po in polys:
        for r in po:
            q=ring(r)
            if not any(-100<x<-25 and -62<y<25 for x,y in q): continue
            ok=True; q=[merc(*c) for c in q]; p.moveTo(*q[0]); [p.lineTo(*c) for c in q[1:]]; p.close()
    if ok: PATH[g['properties']['name']]=p
c4=lambda c,a=255: skia.Color(*c,a)
SEA=(10,22,42); LAND=(33,62,112); LINE=(92,128,184); DONE=(58,104,84)
def rng(t,a,b): return max(0,min(1,(t-a)/(b-a)))
def smooth(u): return u*u*u*(u*(6*u-15)+10)
# escenas: (inicio, centro lon/lat, px por grado, país)
SC=[(0,-60,-21,14.5,None),(2.6,-58.4,-24.6,62,'Paraguay'),(7.4,-64.5,-41.5,20.5,'Argentina')]
END=12.4; MOVE=1.15
def cam(t):
    k=max(i for i,s in enumerate(SC) if t>=s[0]); s=SC[k]
    if k==0: return s[1],merc(0,s[2])[1],s[3]*(1+.02*t)
    p=SC[k-1]; u=smooth(rng(t,s[0],s[0]+MOVE)); dr=1+.012*max(0,t-s[0]-MOVE)
    zp=p[3]*(1.05 if k==1 else 1.04)
    z=math.exp(math.log(zp)*(1-u)+math.log(s[3])*u)*(1-.22*math.sin(math.pi*u)*(k>1))*dr
    return p[1]*(1-u)+s[1]*u, merc(0,p[2])[1]*(1-u)+merc(0,s[2])[1]*u, z
DATA={'Paraguay':dict(k='EN PARAGUAY',v=625,pre='G.',u='por litro de diésel',n='7,2 % del precio · Apesa',
        s=['En Paraguay le quedan','unos 625 guaraníes por litro.']),
      'Argentina':dict(k='EN ARGENTINA',v=182,pre='$',u='por litro de nafta súper',n='Cerca del 8 % del precio · cámara Cesane',
        s=['En Argentina, unos','182 pesos por litro.'])}
SUBS=[(.2,2.5,'¿Cuánto le queda a la estación|por cada litro que vende?')]
surf=skia.Surface(WI,HE)
def frame(t):
    cv=surf.getCanvas(); cv.clear(c4(SEA)); cx,cy,z=cam(t)
    cv.save(); cv.translate(540,760); cv.scale(z,z); cv.translate(-cx,-cy)
    act=[s for s in SC if s[4] and t>=s[0]]; cur=act[-1] if act else None
    for n,p in PATH.items():
        cv.drawPath(p,skia.Paint(Color=c4(DONE if any(s[4]==n for s in act[:-1]) else LAND),AntiAlias=True))
    for p in PATH.values(): cv.drawPath(p,skia.Paint(Color=c4(LINE),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=1.6/z))
    if cur:
        a=rng(t,cur[0]+.35,cur[0]+.9); p=PATH[cur[4]]
        cv.drawPath(p,skia.Paint(Color=c4(G,int(150*a)),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,26/z)))
        cv.drawPath(p,skia.Paint(Color=c4(G,int(255*a)),AntiAlias=True))
        cv.drawPath(p,skia.Paint(Color=c4(W,int(255*a)),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=3.5/z))
    cv.restore()
    # degradado para que se lea el texto
    for y0,y1 in((0,430),(1920,1000)):
        cv.drawRect(skia.Rect.MakeLTRB(0,min(y0,y1),WI,max(y0,y1)),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,y0),(0,y1)],[c4(SEA,245),c4(SEA,0)])))
    im=Image.fromarray(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).convert('RGB')
    f=Frame.__new__(Frame); f.im=im; f.d=ImageDraw.Draw(im)
    if not cur:
        f.t(540,150,'¿CUÁNTO GANA UNA',BB(118),W,'ma'); f.t(540,262,'ESTACIÓN DE SERVICIO',BB(118),G,'ma'); f.t(540,388,'EN CADA PAÍS?',BB(84),W,'ma')
        for a,b,s in SUBS:
            if a<=t<b: f.sub(s)
    else:
        D_=DATA[cur[4]]; r=t-cur[0]
        if r>.5:
            f.t(540,130,'LO QUE LE QUEDA A LA ESTACIÓN',BC(38),G,'ma'); f.t(540,178,D_['k'],BB(150),W,'ma')
        if r>1.3:
            v=round(D_['v']*ease(rng(r,1.3,2.7))); txt=str(v); fv=BB(250); fp=BB(110)
            wv=f.d.textlength(txt,font=fv); wp=f.d.textlength(D_['pre'],font=fp); x=540-(wv+wp+24)/2
            col=G if r>2.7 else W
            f.d.text((x,1385),D_['pre'],font=fp,fill=col,anchor='ls',stroke_width=5,stroke_fill=SEA)
            f.d.text((x+wp+24,1385),txt,font=fv,fill=col,anchor='ls',stroke_width=6,stroke_fill=SEA)
            f.d.text((540,1410),D_['u'],font=BBo(44),fill=W,anchor='ma',stroke_width=4,stroke_fill=SEA)
            f.d.text((540,1468),D_['n'],font=BS(32),fill=M,anchor='ma',stroke_width=3,stroke_fill=SEA)
        if r>.7: f.sub(D_['s'][0 if r<2.2 else 1])
    f.t(540,1700,'Muestra de estilo · energiaslatam.com',BS(30),M,'ma')
    for i,c in enumerate([(213,43,30),(255,255,255),(0,56,168)]): f.d.rectangle([0,i*9,1080,i*9+9],fill=c)
    return im
if __name__=='__main__':
    if 'hoja' in sys.argv:
        ts=[1,2.9,3.4,4.4,6.5,7.9,8.5,9.4,11.5]; s=Image.new('RGB',(9*270,480))
        for i,t in enumerate(ts): s.paste(frame(t).resize((270,480)),(i*270,0))
        s.save(OUT+'hoja.jpg',quality=88); sys.exit()
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',OUT+'tmp.mp4'],stdin=subprocess.PIPE)
    for k in range(int(END*FPS)): p.stdin.write(frame(k/FPS).tobytes())
    p.stdin.close(); assert p.wait()==0; os.replace(OUT+'tmp.mp4',OUT+'muestra.mp4')
