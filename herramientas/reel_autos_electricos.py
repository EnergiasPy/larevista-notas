import subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/home/claude/chart/'
W,H=1080,1920; FPS=30
BG=(12,22,40); NAVY2=(22,38,66); WHITE=(244,246,249); MUT=(150,166,186); GREEN=(118,196,110); ORANGE=(240,140,40); GRAY=(110,124,144)
BB=lambda s: ImageFont.truetype(F+'BebasNeue-Regular.ttf',s)
BS=lambda s: ImageFont.truetype(F+'Barlow-SemiBold.ttf',s)
BBo=lambda s: ImageFont.truetype(F+'Barlow-Bold.ttf',s)
BC=lambda s: ImageFont.truetype(F+'BarlowCondensed-Bold.ttf',s)
logo=Image.open('/home/claude/larevista-notas/site/logo-latam-v2-512.png').convert('RGBA').resize((150,150),Image.LANCZOS)
m=Image.new('L',logo.size,0); ImageDraw.Draw(m).ellipse([2,2,147,147],fill=255); logo.putalpha(m)
def ease(t): t=max(0,min(1,t)); return 1-(1-t)**3
def fade(t,a,b): return max(0,min(1,(t-a)/(b-a)))
def fmt(n): return f'{int(round(n)):,}'.replace(',','.')
def base():
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    for i,c in enumerate([(213,43,30),(255,255,255),(0,56,168)]): d.rectangle([0,i*8,W,i*8+8],fill=c)
    d.text((70,80),'ENERGÍAS LATAM · PARAGUAY',font=BC(34),fill=GREEN)
    d.text((70,H-120),'Datos: CADAM, vehículos 0 km. 2026: enero a octubre.',font=BS(28),fill=MUT)
    d.text((70,H-78),'energiaslatam.com',font=BC(36),fill=WHITE)
    return im,d
def ctext(d,y,t,f,c):
    w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=c)
def bars(d,t,year,sub,rows,maxv,y0):
    a=ease(fade(t,0,0.4))
    d.text((70,y0),year,font=BB(220),fill=WHITE)
    d.text((70,y0+225),sub,font=BS(38),fill=MUT)
    for i,(lab,v,c,hi,approx) in enumerate(rows):
        p=ease(fade(t,0.3+i*0.35,1.3+i*0.35))
        y=y0+330+i*220
        d.text((70,y),lab,font=BBo(42) if hi else BS(40),fill=GREEN if hi else WHITE)
        bw=max(10,int(900*(v/maxv)*p)) if v>0 else 0
        if hi:
            d.rounded_rectangle([66,y+62,74+bw,y+146],radius=14,outline=GREEN,width=4)
        d.rounded_rectangle([70,y+66,70+bw,y+142],radius=12,fill=c)
        num=(('≈ ' if approx else '')+fmt(v*p))
        f=BB(74)
        tx=70+bw+24
        if tx+d.textlength(num,font=f)>W-60: tx=70+bw-24-d.textlength(num,font=f); col=BG
        else: col=GREEN if hi else WHITE
        d.text((tx,y+64),num,font=f,fill=col)
frames=[]
def scene(dur,fn):
    n=int(dur*FPS)
    for k in range(n): frames.append((fn,k/FPS,dur))
def s1(t,dur):
    im,d=base()
    a=fade(t,0,0.5)
    ctext(d,640,'¿CUÁNTOS AUTOS',BB(150),WHITE)
    ctext(d,790,'ELÉCTRICOS',BB(150),GREEN)
    ctext(d,940,'ENTRAN A PARAGUAY?',BB(150),WHITE)
    if t>1.2: ctext(d,1140,'Mirá cómo cambió en un año',BS(48),MUT)
    return im
R25=[('A combustión',35000,GRAY,False,True),('Híbridos',3191,ORANGE,False,False),('Eléctricos puros',858,GREEN,True,False)]
R26=[('A combustión',36400,GRAY,False,True),('Híbridos',7000,ORANGE,False,True),('Eléctricos puros',1600,GREEN,True,True)]
MX=37000
def s2(t,dur):
    im,d=base(); bars(d,t,'2025','Todo el año: unos 39.000 autos 0 km',R25,MX,260); return im
def s3(t,dur):
    im,d=base(); bars(d,t,'2026','Enero a octubre: 45.000 autos 0 km',R26,MX,260)
    if t>2.6:
        p=ease(fade(t,2.6,3.1))
        d.rounded_rectangle([70,1480,1010,1640],radius=18,fill=NAVY2)
        d.text((110,1500),'CASI EL DOBLE',font=BB(80),fill=GREEN)
        d.text((110,1585),'de eléctricos puros que en todo 2025, en solo 10 meses',font=BS(32),fill=WHITE)
    return im
def s4(t,dur):
    im,d=base()
    ctext(d,560,'858',BB(200),MUT)
    ctext(d,770,'↓',BS(90),GREEN) if False else None
    d.polygon([(W/2-40,800),(W/2+40,800),(W/2,870)],fill=GREEN)
    v=858+(1600-858)*ease(fade(t,0.3,1.6))
    ctext(d,890,'≈ '+fmt(v),BB(240),GREEN)
    ctext(d,1160,'eléctricos puros, y siguen creciendo',BS(50),WHITE)
    return im
def s5(t,dur):
    im,d=base()
    ctext(d,620,'¿TU ESTACIÓN',BB(170),WHITE)
    ctext(d,790,'ESTÁ PREPARADA?',BB(170),GREEN)
    if t>0.8: ctext(d,1010,'Carga, espacio y energía: pensalo hoy',BS(46),MUT)
    if t>1.2:
        im.paste(logo,((W-150)//2,1190),logo)
        ctext(d,1360,'Seguinos: la noticia del sector todos los días',BS(36),WHITE)
    return im
def s5(t,dur):
    im,d=base()
    ctext(d,430,'HOY, ¿DÓNDE CARGAN?',BB(130),WHITE)
    items=[('EN CASA','En casas particulares'),('EN SHOPPINGS','Centros de carga'),('EN LAS AGENCIAS','Donde compraron el auto')]
    for i,(a,b) in enumerate(items):
        p=ease(fade(t,0.4+i*0.5,0.9+i*0.5))
        if p<=0: continue
        y=650+i*230
        d.rounded_rectangle([90,y,990,y+190],radius=20,fill=NAVY2)
        d.rectangle([90,y,102,y+190],fill=GREEN)
        d.text((140,y+30),a,font=BB(84),fill=GREEN)
        d.text((140,y+120),b,font=BS(38),fill=WHITE)
    if t>2.2: ctext(d,1400,'En la estación, casi nadie',BS(50),MUT)
    return im
def s6(t,dur):
    im,d=base()
    ctext(d,520,'MÁS AUTOS',BB(170),WHITE)
    ctext(d,690,'ELÉCTRICOS =',BB(170),WHITE)
    ctext(d,860,'MÁS PUNTOS',BB(170),GREEN)
    ctext(d,1030,'DE CARGA',BB(170),GREEN)
    if t>1.4:
        d.rounded_rectangle([90,1260,990,1470],radius=20,fill=NAVY2)
        ctext(d,1290,'Lo anticiparon en Energías Paraguay 2026',BBo(40),WHITE)
        ctext(d,1350,'Marcelo Benítez Núñez, director de Combustibles',BS(36),MUT)
        ctext(d,1400,'del MIC, y Automotor, con su híbrida enchufable',BS(36),MUT)
    return im
def s7(t,dur):
    im,d=base()
    ctext(d,420,'SI SOS ESTACIONERO:',BB(130),GREEN)
    ctext(d,600,'¿SE LO VAS A',BB(150),WHITE)
    ctext(d,750,'DEJAR A OTROS',BB(150),WHITE)
    if t>1.4:
        ctext(d,930,'O VAS A TOMAR',BB(150),GREEN)
        ctext(d,1080,'VOS EL NEGOCIO?',BB(150),GREEN)
    if t>2.6:
        im.paste(logo,((W-150)//2,1300),logo)
        ctext(d,1470,'Seguinos: la noticia del sector todos los días',BS(36),WHITE)
    return im

SL=1.5
scene(3.0*SL,s1); scene(5.0*SL,s2); scene(5.0*SL,s3); scene(2.8*SL,s4); scene(3.5*SL,s5); scene(4.0*SL,s6); scene(4.6*SL,s7)
out='/tmp/claude-0/ev/ev.tmp.mp4'
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','/tmp/claude-0/ev/music.wav','-shortest','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart',out],stdin=subprocess.PIPE)
prev=None
for i,(fn,t,dur) in enumerate(frames):
    im=fn(t/SL,dur/SL)
    # fade in/out por escena
    a=min(1,t/0.35,(dur-t)/0.35)
    if a<1: im=Image.blend(Image.new('RGB',(W,H),BG),im,max(0,a))
    p.stdin.write(im.tobytes())
    if i in (90,560,900,1080,1240): im.save(f'/tmp/claude-0/ev/chk{i}.jpg',quality=80)
p.stdin.close(); p.wait(); print(p.returncode, len(frames))
