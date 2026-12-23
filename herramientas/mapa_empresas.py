# Reel "La empresa de energía más grande de cada país" sobre el recorrido de mapa_reel.py
# Facturación 2025 en millones de USD (Bolivia: 2024). Fuentes al pie de cada dato:
#  Paraguay  Itaipú: ingresos operativos 2025 auditados = 3.017 (Brasil 2.331 + Paraguay 686; mitad = 1.508)
#            ANDE G. 8,3 billones (2025) / 7.550 G./USD promedio 2025 BCP = 1.099
#  Surinam   Staatsolie, ingresos consolidados 2025 = 832
#  Guyana    ExxonMobil Guyana Ltd, ingresos 2025 G$ 1,71 billones / 210 = 8.143
#  Uruguay   ANCAP balance 2025, ingresos netos $ 85.547 M = USD 2.191 M (UTE: 2.034)
#  Perú      Refinería La Pampilla (Repsol), Memoria 2025 consolidada = 4.118 (Petroperú: 3.380)
#  Bolivia   YPFB ventas 2024 Bs 31.583 M / 6,96 oficial = 4.538
#  Ecuador   EP Petroecuador: BCE boletín 4T 2025, 6.190 crudo + 151 derivados + 5.486 venta interna = 11.827 (piso)
#  Venezuela PDVSA ingresos facturados 2025, estimación del sector = 13.700
#  Ene-sep 2026: Ecopetrol COP 103,887 billones / 3.500 (6-K) = 29.682 · Empresas Copec grupo 26.296 (solo combustibles: no encontrado) · PDVSA 18.700 (estimación)
#  No encontrado ene-sep 2026: ANDE, ANCAP, YPFB, La Pampilla (1T: 1.293), Petroecuador (exportó 7.004 ene-oct)
#  Ene-sep 2026 (6-K 3T26): YPF 18.077 (9M25: 13.892) · Petrobras 90.104 (9M25: 65.587)
#  Argentina YPF 6-K 4T25 = 18.448 · Chile Copec (combustibles) 4T25 = 21.007 (grupo: 29.638)
#  Colombia  Ecopetrol COP 119,694 billones / 4.053 = 29.533 · Brasil Petrobras 6-K 4T25 = 89.195
import sys, math, os, subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import mapa_reel as mr
from mapa_reel import *
E=[('Suriname','SURINAM','STAATSOLIE','Petróleo',832,'Dato 2025','Staatsolie, la petrolera estatal,|unos 830 millones.'),
('Uruguay','URUGUAY','ANCAP','Petróleo y combustibles',2191,'Dato 2025','ANCAP, la petrolera estatal,|unos 2.200 millones.'),
('Paraguay','PARAGUAY','ITAIPÚ','Electricidad',3017,'Binacional: mitad de Paraguay y mitad de Brasil','Itaipú, 3.000 millones. Solo la mitad|paraguaya ya supera a la ANDE.'),
('Peru','PERÚ','LA PAMPILLA','Refinería de Repsol',4118,'Dato 2025','La refinería La Pampilla, de Repsol,|supera a Petroperú.'),
('Bolivia','BOLIVIA','YPFB','Gas y petróleo',4538,'Dato 2024, al cambio oficial','YPFB vendió por|unos 4.500 millones en 2024.'),
('Guyana','GUYANA','EXXONMOBIL','Petróleo',8143,'2025: ExxonMobil Guyana','ExxonMobil, 8.100 millones. El país|produce petróleo desde fines de 2019.'),
('Ecuador','ECUADOR','PETROECUADOR','Petróleo',11827,'2025, al menos: exportación más venta interna','Petroecuador, más de|11.800 millones.'),
('Venezuela','VENEZUELA','PDVSA','Petróleo',13700,'Estimación · Enero a septiembre de 2026: ya van 18.700','PDVSA, unos 13.700 millones.|En 2026 ya los superó.'),
('Argentina','ARGENTINA','YPF','Petróleo y gas',18448,'Enero a septiembre de 2026: ya van 18.077','YPF, 18.400 millones. Y en 2026|casi lo igualó en nueve meses.'),
('Chile','CHILE','COPEC','Combustibles',21007,'2025: solo el negocio de combustibles','Copec, 21.000 millones|solo en combustibles.'),
('Colombia','COLOMBIA','ECOPETROL','Petróleo y gas',29533,'Enero a septiembre de 2026: ya van 29.682','Ecopetrol,|29.500 millones.'),
('Brazil','BRASIL','PETROBRAS','Petróleo y gas',89195,'Enero a septiembre de 2026: ya van 90.104','Y Petrobras: 89.000 millones.|El triple que Ecopetrol.')]
def bb(n):
    best=None
    for g in T['objects']['countries']['geometries']:
        if g['properties']['name']!=n: continue
        for po in ([g['arcs']] if g['type']=='Polygon' else g['arcs']):
            q=[merc(*c) for c in ring(po[0])]; xs=[a for a,_ in q]; ys=[b for _,b in q]
            b=(min(xs),min(ys),max(xs),max(ys)); s=(b[2]-b[0])*(b[3]-b[1])
            if best is None or s>best[0]: best=(s,b)
    return best[1]
MOVE=1.15
# Voz de Nico: (audio, inicio, fin) medidos con silencedetect
AU=OUT+'audio/'
VO=[('largo',0,3.88)]+[('corto',0,3.60),('largo',4.437,8.13),('largo',8.379,14.33),('largo',14.965,20.50),('largo',21.127,25.70),('corto',4.046,11.389),
    ('largo',26.210,29.46),('largo',29.929,35.20),('largo',35.810,41.78),('largo',42.312,46.07),('largo',46.531,49.40),('largo',49.778,54.65)]
VF=[('largo',55.063,56.66),('largo',57.092,62.20),('largo',62.660,65.306)]
I0=4.5; VIN,COLA=.5,.9
DURS=[max(5.0,VIN+b-a+COLA) for _,a,b in VO[1:]]
T2=7.5; T3=T2+.5+(62.20-57.092)+.45; FIN=T3+65.306-62.660+1.6
E26=[('PETROBRAS','Brasil',90104),('ECOPETROL','Colombia',29682),('COPEC','Chile, grupo completo',26296),('PDVSA','Venezuela, estimación',18700),('YPF','Argentina',18077)]
CAM=[(-60,merc(0,-21)[1],14.5)]
for e in E:
    b=bb(e[0]); CAM.append(((b[0]+b[2])/2,(b[1]+b[3])/2,min(800/(b[2]-b[0]),690/(b[3]-b[1]))))
CAM.append((-60,merc(0,-21)[1],14.5))
ST=[0,I0]
for d in DURS: ST.append(ST[-1]+d)
END=ST[-1]+FIN
def cam(t):
    k=max(i for i,s in enumerate(ST) if t>=s); c=CAM[k]
    if k==0: return c[0],c[1],c[2]*(1+.02*t)
    p=CAM[k-1]; r=t-ST[k]; u=smooth(rng(r,0,MOVE)); zp=p[2]*(1+(.012*(ST[k]-ST[k-1]-MOVE) if k>1 else .02*I0))
    z=math.exp(math.log(zp)*(1-u)+math.log(c[2])*u)*(1-.25*math.sin(math.pi*u)*(1<k<=len(E)))*(1+.012*max(0,r-MOVE))
    return p[0]*(1-u)+c[0]*u,p[1]*(1-u)+c[1]*u,z
def st(f,x,y,s,fo,c,an='ma',w=4): f.d.text((x,y),s,font=fo,fill=c,anchor=an,stroke_width=w,stroke_fill=SEA)
# Logos: archivo oficial (PNG con fondo transparente o blanco) en LOGOS/<país en inglés>.png; si falta, va el nombre
LOGOS=os.environ.get('LOGOS','/home/claude/mapa23/logos/'); LG={}
for e in E:
    q=os.path.join(LOGOS,e[0]+'.png')
    if os.path.exists(q):
        g=Image.open(q).convert('RGBA'); w=Image.new('RGBA',g.size,(255,255,255,255)); w.alpha_composite(g); w=w.convert('RGB')
        from PIL import ImageChops
        b=ImageChops.difference(w,Image.new('RGB',w.size,(255,255,255))).convert('L').point(lambda v:255*(v>14)).getbbox(); w=w.crop(b); k=min(400/w.width,250/w.height)
        LG[e[0]]=w.resize((round(w.width*k),round(w.height*k)),Image.LANCZOS)
        if e[0]=='Peru':  # el logo es de Repsol: aclarar que el dato es de la refinería
            g=LG[e[0]]; k=190/g.height; g=g.resize((round(g.width*k),190),Image.LANCZOS)
            c=Image.new('RGB',(330,262),(255,255,255)); c.paste(g,(165-g.width//2,0)); ImageDraw.Draw(c).text((165,262),'LA PAMPILLA',font=BB(68),fill=BG,anchor='mb'); LG[e[0]]=c
def frame(t):
    k=max(i for i,s in enumerate(ST) if t>=s); r=t-ST[k]; cur=E[k-1] if 1<=k<=len(E) else None; fin=k>len(E)
    cv=surf.getCanvas(); cv.clear(c4(SEA)); cx,cy,z=cam(t)
    cv.save(); cv.translate(540,760); cv.scale(z,z); cv.translate(-cx,-cy)
    done={e[0] for e in E[:max(0,k-1)]} if not fin else {e[0] for e in E}
    for n,p in PATH.items(): cv.drawPath(p,skia.Paint(Color=c4(DONE if n in done else LAND),AntiAlias=True))
    for p in PATH.values(): cv.drawPath(p,skia.Paint(Color=c4(LINE),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=1.6/z))
    if cur:
        a=rng(r,.35,.9); p=PATH[cur[0]]
        cv.drawPath(p,skia.Paint(Color=c4(G,int(150*a)),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,26/z)))
        cv.drawPath(p,skia.Paint(Color=c4(G,int(255*a)),AntiAlias=True))
        cv.drawPath(p,skia.Paint(Color=c4(W,int(255*a)),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=3.5/z))
    cv.restore()
    for y0,y1 in((0,430),(1920,1000)):
        cv.drawRect(skia.Rect.MakeLTRB(0,min(y0,y1),WI,max(y0,y1)),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,y0),(0,y1)],[c4(SEA,245),c4(SEA,0)])))
    if fin: cv.drawRect(skia.Rect.MakeWH(WI,HE),skia.Paint(Color=c4(SEA,int(205*rng(r,.2,.9)))))
    im=Image.fromarray(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).convert('RGB')
    f=Frame.__new__(Frame); f.im=im; f.d=ImageDraw.Draw(im)
    if k==0:
        f.t(540,140,'LA EMPRESA DE ENERGÍA',BB(118),W,'ma'); f.t(540,252,'MÁS GRANDE',BB(150),G,'ma'); f.t(540,400,'DE CADA PAÍS DE SUDAMÉRICA',BB(76),W,'ma')
        f.sub('¿Cuál es la empresa de energía|que más factura en cada país?')
    elif cur:
        if r>.45:
            st(f,540,120,'LA MÁS GRANDE DE',BC(40),G); st(f,540,168,cur[1],BB(150),W)
        if r>.8:
            u=ease(rng(r,.8,1.2))
            if cur[0] in LG:
                g=LG[cur[0]]; w,h=(g.width+76)*u,(g.height+60)*u
                f.d.rounded_rectangle([540-w/2,765-h/2,540+w/2,765+h/2],24,fill=(255,255,255),outline=BG,width=4)
                if u>.1:
                    q=g.resize((max(1,round(g.width*u)),max(1,round(g.height*u))),Image.LANCZOS); im.paste(q,(540-q.width//2,765-q.height//2))
            else:
                fo=BB(int(96*u)+1); tw=f.d.textlength(cur[2],font=fo); h=int(130*u); w=tw+70*u
                f.d.rounded_rectangle([540-w/2,765-h/2,540+w/2,765+h/2],20,fill=(255,255,255),outline=BG,width=4)
                f.d.text((540,769),cur[2],font=fo,fill=BG,anchor='mm')
        if r>1.2:
            v=round(cur[4]*ease(rng(r,1.2,2.5))); txt=nf(v); fv=BB(220); fp=BB(100); ok=r>2.5
            wv=f.d.textlength(txt,font=fv); wp=f.d.textlength('US$',font=fp); x=540-(wv+wp+24)/2; c=G if ok else W
            st(f,540,1130,'FACTURACIÓN '+('2024' if cur[0]=='Bolivia' else '2025'),BC(46),W)
            st(f,x,1370,'US$',fp,c,'ls',5); st(f,x+wp+24,1370,txt,fv,c,'ls',6)
            st(f,540,1392,'millones de dólares · '+cur[3],BBo(40),W); st(f,540,1448,cur[5],BBo(34) if '2026' in cur[5] else BS(30),G if '2026' in cur[5] else M,w=3)
        if r>.7: f.sub(cur[6])
    elif r>=T2:
        r-=T2
        f.t(540,150,'ASÍ VIENE 2026',BB(150),G,'ma'); f.t(540,318,'Enero a septiembre, en millones de dólares',BBo(38),W,'ma')
        for i,(n,c,v) in enumerate(E26):
            a=ease(rng(r,.2+i*.15,.9+i*.15)); y=450+i*180
            if a<=0: continue
            fo=BBo(52); f.t(70,y,n,fo,W); f.t(86+f.d.textlength(n,font=fo),y+18,c,BS(32),M); f.t(1010,y-8,nf(round(v*a)),BB(80),W,'ra')
            f.d.rounded_rectangle([70,y+80,1010,y+106],13,fill=(23,48,90)); f.d.rounded_rectangle([70,y+80,70+max(26,940*v/90104*a),y+106],13,fill=G)
        f.t(540,1372,'Cinco empresas con datos a septiembre.',BS(30),M,'ma'); f.t(540,1412,'Copec incluye forestal y otros negocios.',BS(30),M,'ma')
        f.sub('Pero en 2026 cambia el orden: PDVSA|pasó a YPF, según estimaciones.' if r<T3-T2-.1 else '¿Cuál te sorprendió?|Contanos y seguinos.')
        f.t(540,1790,'Voz generada con IA',BS(26),M,'ma')
    else:
        f.t(540,110,'ASÍ QUEDA LA TABLA',BB(110),W,'ma'); f.t(540,226,'Facturación 2025, en millones de dólares',BS(34),M,'ma')
        for i,e in enumerate(sorted(E,key=lambda e:-e[4])):
            a=ease(rng(r,.5+i*.12,1.1+i*.12)); y=315+i*96
            if a<=0: continue
            py=e[0]=='Paraguay'; f.t(70,y,f'{e[2]}',BBo(38),G if py else W); f.t(1010,y-4,nf(e[4]),BB(52),G if py else W,'ra')
            f.t(80+f.d.textlength(e[2],font=BBo(38)),y+7,e[1].capitalize(),BS(28),M)
            f.d.rounded_rectangle([70,y+54,1010,y+72],9,fill=(23,48,90)); f.d.rounded_rectangle([70,y+54,70+max(12,940*e[4]/89195*a),y+72],9,fill=G)
        f.t(540,1472,'2025, salvo Bolivia (2024). PDVSA: estimación. Itaipú: 50 % de Paraguay.',BS(27),M,'ma')
        if r>.4: f.sub('Así cerró 2025.')
    f.t(540,1720,'energiaslatam.com',BBo(34),W,'ma')
    for i,c in enumerate([(213,43,30),(255,255,255),(0,56,168)]): f.d.rectangle([0,i*9,1080,i*9+9],fill=c)
    return im
if __name__=='__main__':
    if 'hoja' in sys.argv:
        ts=[1]+[s+3.2 for s in ST[1:-1]]+[ST[-1]+4,ST[3]+.55]; s=Image.new('RGB',(7*300,2*533))
        for i,t in enumerate(ts): s.paste(frame(t).resize((300,533)),((i%7)*300,(i//7)*533))
        s.save(OUT+'hoja2.jpg',quality=88); print(END); sys.exit()
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-movflags','+faststart',OUT+'tmp.mp4'],stdin=subprocess.PIPE)
    for k in range(int(END*FPS)): p.stdin.write(frame(k/FPS).tobytes())
    p.stdin.close(); assert p.wait()==0
    import numpy as np
    SR=44100; src={}
    for n in('largo','corto'):
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',AU+n+'.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],stdout=subprocess.PIPE,check=True).stdout,np.float32)
        q=x[:len(x)//2205*2205].reshape(-1,2205); q=np.sqrt((q**2).mean(1)); src[n]=x*(.1/np.sqrt((q[q>.02]**2).mean()))
    mix=np.zeros(int(END*SR),np.float32)
    at=[.25]+[ST[i+1]+VIN for i in range(len(E))]+[ST[-1]+.6,ST[-1]+T2+.5,ST[-1]+T3]
    for (n,a,b),t in zip(VO+VF,at):
        y=src[n][int(max(0,a-.05)*SR):int((b+.08)*SR)].copy(); m=int(.02*SR); y[:m]*=np.linspace(0,1,m); y[-m:]*=np.linspace(1,0,m)
        i=int(t*SR); y=y[:len(mix)-i]; mix[i:i+len(y)]+=y
    mix.tofile(OUT+'mix.f32')
    subprocess.run(['ffmpeg','-y','-v','error','-i',OUT+'tmp.mp4','-f','f32le','-ar',str(SR),'-ac','1','-i',OUT+'mix.f32','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','44100','-ac','2','-c:a','aac','-b:a','160k','-movflags','+faststart',OUT+'empresas.mp4'],check=True)
