# Reel "la regla del río" · 25/12/2026. Correr desde /home/claude/chart (fuentes).
# Escenas dibujadas con matplotlib a 1080x1920. Uso: python3 regla_rio.py muestras
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np, sys
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, Polygon, FancyBboxPatch
import matplotlib.patheffects as pe
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'
W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; AM='#F2C94C'; RD='#FF6B6B'; AG='#2F80C8'; AG2='#1B5E9E'
SH=[pe.withStroke(linewidth=6,foreground='#06101F')]
def lienzo():
    fig=plt.figure(figsize=(10.8,19.2),dpi=100); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1080); ax.set_ylim(1920,0); ax.axis('off')
    g=np.linspace(0,1,256).reshape(-1,1); c0=np.array([6,16,31])/255; c1=np.array([14,40,76])/255
    ax.imshow((c0+(c1-c0)*g)[:, :, None].transpose(0,2,1).reshape(256,1,3),extent=(0,1080,1920,0),aspect='auto',zorder=0)
    return fig,ax
def cabecera(ax,kick,tit,fuente):
    ax.text(60,238,kick,fontfamily=B,fontweight='semibold',fontsize=26,color=M,va='center')
    ax.text(58,318,tit,fontfamily=BB,fontsize=76,color=W,va='center')
    ax.text(60,1500,fuente,fontfamily=B,fontsize=20,color='#6F87A3',va='center')
def subt(ax,txt):
    for i,l in enumerate(txt.split('\n')): ax.text(540,1330+i*62,l,fontfamily=B,fontweight='bold',fontsize=44,color=W,va='center',ha='center',path_effects=SH,zorder=30)
def regla(ax,cam,nivel,marcas=(),ppm=170,etq=None,sub=None,cy=860):
    """cam: metro que queda en el centro vertical; nivel: altura del agua; marcas: [(m,texto,color)]"""
    Y=lambda m: cy-(m-cam)*ppm
    top,bot=380,1440
    # agua detrás y delante de la regla
    yw=max(Y(nivel),top)
    if yw<bot: ax.add_patch(Rectangle((0,yw),1080,bot-yw,color=AG2,alpha=.55,zorder=2))
    # regla
    ax.add_patch(FancyBboxPatch((120,top),210,bot-top,boxstyle='round,pad=0,rounding_size=10',color='#D9DEE5',zorder=3))
    m0=int(np.floor(cam-(bot-cy)/ppm*1.0))-1; m1=int(np.ceil(cam+(cy-top)/ppm))+1
    for dm in range(m0*10,m1*10+1):
        m=dm/10; y=Y(m)
        if not (top+14<y<bot-14): continue
        L=110 if dm%10==0 else (70 if dm%5==0 else 40)
        ax.add_patch(Rectangle((120,y-(3 if dm%10==0 else 1.5)),L,6 if dm%10==0 else 3,color='#14243A',zorder=4))
        if dm%10==0: ax.text(318,y,str(int(m)).replace('-','−'),fontfamily=BB,fontsize=58,color='#C0252D' if m<0 else '#14243A',va='center',ha='right',zorder=6.6)
    if yw<bot:
        ax.add_patch(Rectangle((120,yw),210,bot-yw,color=AG,alpha=.45,zorder=5))
        ax.add_patch(Rectangle((0,yw-4),1080,8,color='#BFE3FF',zorder=6))
    for mc in marcas:
        m,t,c=mc[:3]; dy=30 if len(mc)>3 else -26
        y=Y(m)
        if top+20<y<bot-20:
            ax.add_patch(Rectangle((340,y-2),700,4,color=c,alpha=.9,zorder=7))
            ax.text(352 if len(mc)>3 else 1030,y+dy,t,fontfamily=B,fontweight='bold',fontsize=27,color=c,va='center',ha='left' if len(mc)>3 else 'right',path_effects=SH,zorder=8)
    if etq and top<Y(nivel)<bot:
        ax.text(380,Y(nivel)+70,etq,fontfamily=BB,fontsize=110,color=W,va='center',path_effects=SH,zorder=9)
        if sub: ax.text(384,Y(nivel)+140,sub,fontfamily=B,fontweight='semibold',fontsize=28,color=M,va='center',path_effects=SH,zorder=9)
def corte(ax,nivel_cm):
    """Corte del terreno casi plano: el agua avanza hacia el costado. nivel_cm: 0 a 40"""
    y0=1180; x0=60
    terr=lambda x: y0-(x-x0)*0.085          # pendiente suave (exagerada para que se vea)
    xs=np.linspace(0,1080,50)
    ax.add_patch(Polygon([(0,1440)]+[(x,terr(x) if x>x0 else y0) for x in xs]+[(1080,1440)],closed=True,color='#3B4A3A',zorder=3))
    yw=y0+30-nivel_cm*2.1
    xw=min(1080,x0+(y0-yw)/0.085) if yw<y0 else x0
    ax.add_patch(Polygon([(0,yw),(xw,yw),(xw,terr(xw))]+[(x,terr(x) if x>x0 else y0) for x in xs[::-1] if x<xw]+[(0,y0)],closed=True,color=AG,alpha=.8,zorder=4))
    ax.add_patch(Rectangle((0,yw-3),xw,6,color='#BFE3FF',zorder=5))
    for k,x in enumerate(range(170,1040,105)):
        yb=terr(x); moj=x<xw
        ax.add_patch(Rectangle((x-26,yb-46),52,46,color='#8FA3B8' if moj else '#E6EBF1',zorder=3.5))
        ax.add_patch(Polygon([(x-34,yb-46),(x,yb-76),(x+34,yb-46)],closed=True,color='#6C7F94' if moj else '#C0252D',zorder=3.5))
    return xw

# ---------------- animación ----------------
import subprocess, re, json, os
from multiprocessing import Pool
FPS=30
ORAC=[  # (escena, texto dicho, subtítulo escrito)
 (1,'El río Paraguay nunca estuvo tan alto en Asunción: nueve metros con dos centímetros.','El río Paraguay nunca estuvo tan alto en Asunción: 9 metros con 2 centímetros.'),
 (2,'Para entenderlo, mirá la regla.','Para entenderlo, mirá la regla.'),
 (2,'Hace dos años, el agua estaba acá: un metro sesenta y uno bajo cero.','Hace dos años, el agua estaba acá: 1,61 m bajo cero.'),
 (2,'El mínimo histórico.','El mínimo histórico.'),
 (3,'Desde ahí subió más de diez metros y medio.','Desde ahí subió más de 10 metros y medio.'),
 (3,'Como un edificio de tres pisos.','Como un edificio de tres pisos.'),
 (4,'En el camino pasó todas las grandes crecidas.','En el camino pasó todas las grandes crecidas.'),
 (4,'Y en Nochebuena, por un centímetro, la de mil novecientos ochenta y tres.','Y en Nochebuena, por un centímetro, la de 1983.'),
 (5,'¿Y mil novecientos cinco?','¿Y 1905?'),
 (5,'Circula que llegó a nueve noventa y tres.','Circula que llegó a 9,93.'),
 (5,'El registro oficial dice otra cosa: ocho ochenta.','El registro oficial dice otra cosa: 8,80.'),
 (6,'Pero el río no solo sube: se abre.','Pero el río no solo sube: se abre.'),
 (6,'Los bañados son casi planos.','Los bañados son casi planos.'),
 (6,'En promedio, cada veinte centímetros cubren cien canchas de fútbol más.','En promedio, cada 20 centímetros cubren 100 canchas de fútbol más.'),
 (7,'Y el pronóstico dice que todavía faltan entre cincuenta y setenta centímetros.','Y el pronóstico dice que todavía faltan entre 50 y 70 centímetros.'),
 (8,'Si tu estación está en zona baja, no mires solo cuánto sube: mirá hacia dónde corre el agua.','Si tu estación está en zona baja, no mires solo cuánto sube: mirá hacia dónde corre el agua.'),
 (8,'Nota completa en energías latam punto com.','Nota completa en energiaslatam.com'),
]
AJUSTES={11:(36.58,39.06),12:(39.51,41.47)}
def tiempos(audio=None):
    """Devuelve [(ini,fin)] por oración. Con audio: reparte por caracteres y ajusta a los silencios."""
    n=[len(o[1]) for o in ORAC]
    if not audio:
        t=0; r=[]
        for k in n: d=k/15.5+0.25; r.append((t,t+d-0.25)); t+=d
        return r,t+0.6
    dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',audio]).decode())
    log=subprocess.run(['ffmpeg','-i',audio,'-af','silencedetect=noise=-32dB:d=0.22','-f','null','-'],capture_output=True,text=True).stderr
    ss=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',log)]; se=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',log)]
    sil=[(a,b) for a,b in zip(ss,se) if a>0.3 and b<dur-0.2]
    ini=se[0] if ss and ss[0]<0.3 and se else 0.0
    fin=ss[-1] if len(ss)>len(sil) and ss[-1]>dur-1.5 else dur
    tot=sum(n); acc=0; r=[]; t0=ini; usados=set()
    for i,k in enumerate(n):
        acc+=k; esp=ini+(fin-ini)*acc/tot
        if i==len(n)-1: r.append((t0,fin)); break
        cand=[(abs((a+b)/2-esp)-0.6*(b-a),j) for j,(a,b) in enumerate(sil) if j not in usados and (a+b)/2>t0+0.5]
        if cand and min(cand)[0]<1.6:
            j=min(cand)[1]; usados.update(range(j+1)); r.append((t0,sil[j][0])); t0=sil[j][1]
        else: r.append((t0,esp)); t0=esp
    for i,v in AJUSTES.items(): r[i]=v   # correcciones a mano tras escuchar los silencios
    return r,dur+0.8
def trozos(txt,maxc=22):
    out=[];cur=''
    for w in txt.split():
        if cur and len(cur)+1+len(w)>maxc: out.append(cur);cur=w
        else: cur=(cur+' '+w).strip()
        if cur[-1] in ':.,?' and len(cur)>9: out.append(cur);cur=''
    if cur: out.append(cur)
    return out
def subtitulo_en(t,T):
    for (a,b),o in zip(T,ORAC):
        if a<=t<b+0.12:
            ch=trozos(o[2]); L=[len(c) for c in ch]; u=(t-a)/max(b-a,0.01)*sum(L); acc=0
            for c,l in zip(ch,L):
                acc+=l
                if u<=acc: return c
            return ch[-1]
    return ''
ease=lambda u: 0 if u<=0 else 1 if u>=1 else u*u*(3-2*u)
lerp=lambda a,b,u: a+(b-a)*u
fm_=lambda v,d=2: (('−' if v<0 else '')+f'{abs(v):.{d}f}').replace('.',',')
def sub2(ax,txt):
    if not txt: return
    L=[txt]
    for i,l in enumerate(L[:2]): ax.text(540,1300+i*64,l,fontfamily=B,fontweight='bold',fontsize=46,color=W,va='center',ha='center',path_effects=SH,zorder=40)
def marca_ia(ax): ax.text(1020,250,'Voz generada con IA',fontfamily=B,fontsize=19,color='#6F87A3',va='center',ha='right')
def escena(ax,k,u,tl,dur):
    """k: escena; u: avance 0-1; tl: segundos dentro de la escena"""
    if k==1:
        cabecera(ax,'Nivel del río Paraguay','ASUNCIÓN, 24 DE DICIEMBRE','Fuente: ANNP, 24 de diciembre de 2026, 21:00')
        niv=lerp(7.4,9.02,ease(tl/2.6))
        regla(ax,8.3,niv,[(9.01,'Récord de 1983 · 9,01 m',AM)],etq=fm_(niv)+' m',sub='Nunca estuvo tan alto' if tl>2.8 else None)
    elif k==2:
        e=ease((tl-0.6)/3.2)
        cabecera(ax,'Nivel del río Paraguay','NOVIEMBRE DE 2024' if e>0.6 else 'ASUNCIÓN, 24 DE DICIEMBRE','Fuente: Dirección de Meteorología e Hidrología')
        niv=lerp(9.02,-1.61,e); cam=lerp(8.3,-0.4,e)
        regla(ax,cam,niv,[(0,'Cero de la regla',M),(9.01,'Récord de 1983 · 9,01 m',AM)],etq=fm_(niv)+' m',sub='Mínimo histórico · 2/11/2024' if e>=1 else None)
    elif k==3:
        e=ease(tl/max(dur-1.6,1)); niv=lerp(-1.61,9.02,e); cam=lerp(-0.4,8.3,e)
        cabecera(ax,'De noviembre de 2024 a diciembre de 2026','EL AGUA SUBIÓ','Fuente: DMH y ANNP')
        regla(ax,cam,niv,[(0,'Cero de la regla',M)],etq=fm_(niv)+' m')
        ax.text(1020,470,'+'+fm_(niv+1.61)+' m',fontfamily=BB,fontsize=120,color=G,va='center',ha='right',path_effects=SH,zorder=20)
        if e>=1:
            for p in range(3):
                ax.add_patch(Rectangle((800,640+p*96),190,86,color='#22395A',ec='#5F7FA6',lw=2,zorder=20))
                for q in range(3): ax.add_patch(Rectangle((822+q*56,664+p*96),34,40,color=AM if (p+q)%2==0 else '#3A557C',zorder=21))
    elif k==4:
        cabecera(ax,'Las grandes crecidas en Asunción','LA REGLA DE LA HISTORIA','Fuente: ANNP, DMH y registros históricos')
        todas=[(7.58,'2019 · 7,58 m',AM),(7.88,'2015 · 7,88 m',AM),(8.55,'1992 · 8,55 m',AM),(8.80,'1905 · 8,80 m',AM),(9.01,'1983 · 9,01 m',AM)]
        paso=min(0.55,(dur*0.5)/5); n=int(tl/paso)+1
        m=todas[:min(n,4)]
        fin=tl>dur*0.5+0.6
        if fin: m=todas[:4]+[(9.01,'1983 · 9,01 m',AM,1),(9.02,'2026 · 9,02 m',RD)]
        niv=lerp(7.3,9.02,ease(tl/(dur*0.5+0.6)))
        regla(ax,8.35,niv,m,ppm=300)
    elif k==5:
        cabecera(ax,'Chequeo de un dato que circula','¿Y LA CRECIDA DE 1905?','Fuente: DMH y registros históricos (Grandes inundaciones en el Paraguay, 2016)')
        ax.text(540,560,'1905',fontfamily=BB,fontsize=230,color=W,va='center',ha='center',path_effects=SH)
        if u>0.22:
            tach=u>0.5
            ax.text(540,800,'9,93 m',fontfamily=BB,fontsize=170,color='#6F87A3' if tach else AM,va='center',ha='center')
            ax.text(540,905,'Lo que circula en redes',fontfamily=B,fontweight='semibold',fontsize=30,color=M,va='center',ha='center')
            if tach: ax.add_patch(Polygon([(300,812),(780,772),(780,790),(300,830)],closed=True,color=RD,zorder=10))
        if u>0.62:
            ax.text(540,1060,'8,80 m',fontfamily=BB,fontsize=190,color=G,va='center',ha='center',path_effects=SH)
            ax.text(540,1170,'Lo que dice el registro histórico',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
    elif k==6:
        cabecera(ax,'El río no solo sube','SE ABRE HACIA LOS COSTADOS','Esquema ilustrativo. Estimación propia sobre datos del BID y la ANNP')
        corte(ax,lerp(2,36,ease(tl/max(dur-1,1))))
        if u>0.45:
            ax.text(60,560,'+20 cm',fontfamily=BB,fontsize=150,color=W,va='center',path_effects=SH)
            ax.text(64,675,'de agua cubren, en promedio,',fontfamily=B,fontweight='semibold',fontsize=34,color=M,va='center')
        if u>0.62:
            ax.text(60,785,'74 HECTÁREAS MÁS',fontfamily=BB,fontsize=112,color=G,va='center',path_effects=SH)
        if u>0.74: ax.text(64,875,'Unas 100 canchas de fútbol',fontfamily=B,fontweight='bold',fontsize=38,color=W,va='center')
    elif k==7:
        cabecera(ax,'Lo que viene','TODAVÍA FALTA','Fuente: Dirección de Meteorología e Hidrología y ANNP')
        Yc=lambda m: 900-(m-9.2)*420
        if u>0.25: ax.add_patch(Rectangle((340,Yc(9.70)),700,Yc(9.50)-Yc(9.70),color=RD,alpha=.28,zorder=6.5))
        regla(ax,9.2,9.02,[(9.02,'Nochebuena · 9,02 m',W)]+([(9.60,'Pico previsto · 9,50 a 9,70 m',RD)] if u>0.25 else [])+([(9.90,'Costanera · unos 9,90 m',AM)] if u>0.6 else []),ppm=420,cy=900)
    elif k==8:
        if u<0.72:
            cabecera(ax,'Si tu estación está en zona baja','MIRÁ HACIA DÓNDE CORRE','Esquema ilustrativo')
            corte(ax,lerp(20,36,ease(u/0.72)))
            ax.text(60,620,'NO MIRES SOLO',fontfamily=BB,fontsize=120,color=W,va='center',path_effects=SH)
            ax.text(60,745,'CUÁNTO SUBE',fontfamily=BB,fontsize=120,color=G,va='center',path_effects=SH)
        else:
            for i,c in enumerate(['#D52B1E','#FFFFFF','#0038A8']): ax.add_patch(Rectangle((0,i*9),1080,9,color=c))
            ax.text(540,700,'LA ESTACIÓN',fontfamily=BB,fontsize=150,color=W,va='center',ha='center'); ax.text(540,850,'DEL FUTURO',fontfamily=BB,fontsize=150,color=G,va='center',ha='center')
            ax.add_patch(Rectangle((470,950),140,7,color=G))
            ax.text(540,1040,'Nota completa en',fontfamily=B,fontweight='semibold',fontsize=36,color=M,va='center',ha='center')
            ax.text(540,1110,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=W,va='center',ha='center')
    marca_ia(ax)
def plan(audio=None):
    T,total=tiempos(audio); E=[]
    ks=sorted(set(o[0] for o in ORAC))
    for k in ks:
        ini=min(T[i][0] for i,o in enumerate(ORAC) if o[0]==k)
        E.append([k,ini])
    E[0][1]=0.0
    for i in range(len(E)): E[i].append(E[i+1][1] if i+1<len(E) else total)
    return T,total,E
def cuadro(fig,ax,t,T,E):
    for k,a,b in E:
        if a<=t<b or (k==E[-1][0] and t>=b):
            ax.cla(); ax.set_xlim(0,1080); ax.set_ylim(1920,0); ax.axis('off')
            g=np.linspace(0,1,64).reshape(-1,1); c0=np.array([6,16,31])/255; c1=np.array([14,40,76])/255
            ax.imshow((c0+(c1-c0)*g).reshape(64,1,3),extent=(0,1080,1920,0),aspect='auto',zorder=0)
            escena(ax,k,(t-a)/(b-a),t-a,b-a)
            if not (k==8 and (t-a)/(b-a)>=0.72): sub2(ax,subtitulo_en(t,T))
            return
def _esc(args):
    k,a,b,T,E,out=args
    fig=plt.figure(figsize=(10.8,19.2),dpi=100); ax=fig.add_axes([0,0,1,1])
    n0=int(round(a*FPS)); n1=int(round(b*FPS)); tmp=f'{out}/e{k}.tmp.mp4'
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',tmp],stdin=subprocess.PIPE)
    for n in range(n0,n1):
        cuadro(fig,ax,n/FPS,T,E); fig.canvas.draw(); ff.stdin.write(fig.canvas.buffer_rgba())
    ff.stdin.close(); assert ff.wait()==0; os.replace(tmp,f'{out}/e{k}.mp4'); return k
def render(audio,out='/home/claude/regla25'):
    T,total,E=plan(audio)
    with Pool(4) as p: p.map(_esc,[(k,a,b,T,E,out) for k,a,b in E])
    open(f'{out}/lista.txt','w').write(''.join(f"file 'e{k}.mp4'\n" for k,_,_ in E))
    subprocess.check_call(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{out}/lista.txt','-c','copy',f'{out}/mudo.mp4'])
    subprocess.check_call(['ffmpeg','-v','error','-y','-i',f'{out}/mudo.mp4','-i',audio,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-af','apad','-shortest',f'{out}/regla-rio.mp4'])
    print(json.dumps({'total':total,'escenas':E}))
def pruebas(audio=None,out='/home/claude/regla25'):
    T,total,E=plan(audio); fig=plt.figure(figsize=(10.8,19.2),dpi=100); ax=fig.add_axes([0,0,1,1]); i=0
    for k,a,b in E:
        for f in (0.35,0.93):
            cuadro(fig,ax,a+(b-a)*f,T,E); fig.savefig(f'{out}/p{i:02d}.png'); i+=1
    print(total,E)
def muestras():
    out='/home/claude/regla25/'
    fig,ax=lienzo(); cabecera(ax,'Nivel del río Paraguay','ASUNCIÓN, HOY','Fuente: ANNP, 24 de diciembre de 2026, 21:00')
    regla(ax,8.3,9.02,[(9.01,'Récord de 1983 · 9,01 m',AM)],etq='9,02 m',sub='Nunca estuvo tan alto')
    subt(ax,'El río Paraguay nunca\nestuvo tan alto'); fig.savefig(out+'m1.png'); plt.close(fig)
    fig,ax=lienzo(); cabecera(ax,'Nivel del río Paraguay','NOVIEMBRE DE 2024','Fuente: Dirección de Meteorología e Hidrología')
    regla(ax,-0.4,-1.61,[(0,'Cero de la regla',M)],etq='−1,61 m',sub='Mínimo histórico · 2/11/2024')
    subt(ax,'Hace dos años,\nel agua estaba acá'); fig.savefig(out+'m2.png'); plt.close(fig)
    fig,ax=lienzo(); cabecera(ax,'Las grandes crecidas','LA REGLA DE LA HISTORIA','Fuente: ANNP, DMH y registros históricos')
    regla(ax,8.35,9.02,[(9.02,'2026 · 9,02 m',RD),(8.80,'1905 · 8,80 m',AM),(8.55,'1992 · 8,55 m',AM),(7.88,'2015 · 7,88 m',AM),(7.58,'2019 · 7,58 m',AM)],ppm=300)
    subt(ax,'Pasó todas las\ngrandes crecidas'); fig.savefig(out+'m3.png'); plt.close(fig)
    fig,ax=lienzo(); cabecera(ax,'El río no solo sube','SE ABRE HACIA LOS COSTADOS','Esquema ilustrativo. Estimación propia sobre datos del BID y la ANNP')
    corte(ax,34)
    ax.text(60,560,'+20 cm',fontfamily=BB,fontsize=150,color=W,va='center',path_effects=SH)
    ax.text(64,680,'de agua cubren, en promedio,',fontfamily=B,fontweight='semibold',fontsize=34,color=M,va='center')
    ax.text(60,790,'74 HECTÁREAS MÁS',fontfamily=BB,fontsize=112,color=G,va='center',path_effects=SH)
    ax.text(64,880,'Unas 100 canchas de fútbol',fontfamily=B,fontweight='bold',fontsize=38,color=W,va='center')
    subt(ax,'Cada veinte centímetros,\ncien canchas de fútbol'); fig.savefig(out+'m4.png'); plt.close(fig)
if __name__=='__main__':
    a=sys.argv[1] if len(sys.argv)>1 else 'muestras'
    if a=='muestras': muestras()
    elif a=='pruebas': pruebas(sys.argv[2] if len(sys.argv)>2 else None)
    else: render(sys.argv[2])
