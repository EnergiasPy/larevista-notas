import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/rep30c/'; os.makedirs(O,exist_ok=True)
N=7
ID='2026-11-30-represas-corpus-christi-itati-ita-cora-paraguay-argentina'
def rb(ax,x,y,w,h,c,r=14): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
def base(n, kicker):
    fig=plt.figure(figsize=(10.8,13.5),dpi=100,facecolor=BG); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1080); ax.set_ylim(1350,0); ax.axis('off')
    for i,c in enumerate(['#D52B1E','#FFFFFF','#0038A8']): ax.add_patch(Rectangle((0,i*7),1080,7,color=c))
    if kicker: ax.text(70,110,kicker,fontfamily=BC,fontweight='bold',fontsize=26,color=G,va='center')
    ax.text(1010,1295,'energiaslatam.com',fontfamily=BC,fontweight='bold',fontsize=28,color=W,va='center',ha='right')
    ax.text(70,1295,f'{n}/{N}',fontfamily=BC,fontweight='bold',fontsize=24,color=M,va='center')
    if n<N: ax.text(540,1295,'Deslizá  »',fontfamily=B,fontweight='semibold',fontsize=22,color=M,va='center',ha='center')
    return fig,ax
def title(ax,lines,y0=200,size=84,step=92,green_last=True):
    for i,l in enumerate(lines): ax.text(66,y0+i*step,l,fontfamily=BB,fontsize=size,color=G if (green_last and i==len(lines)-1) else W,va='center')
    return y0+len(lines)*step
def cards(ax,items,y0,h=140,gap=22):
    for k,(t,s) in enumerate(items):
        y=y0+k*(h+gap); rb(ax,60,y,960,h,CARD); ax.add_patch(Rectangle((60,y),10,h,color=G))
        ax.text(100,y+h*0.36,t,fontfamily=B,fontweight='bold',fontsize=31,color=W,va='center')
        ax.text(100,y+h*0.68,s,fontfamily=B,fontweight='semibold',fontsize=23,color=M,va='center')
def big3(ax,y,items,fs=62,col=None):
    for k,(big,t) in enumerate(items):
        yy=y+60+k*175; rb(ax,60,yy,960,150,CARD); ax.add_patch(Rectangle((60,yy),10,150,color=(col[k] if col else G)))
        ax.text(100,yy+60,big,fontfamily=BB,fontsize=fs,color=W,va='center')
        ax.text(102,yy+118,t,fontfamily=B,fontweight='semibold',fontsize=24,color=M,va='center')
def save(fig,k): fig.savefig(O+f'c{k}.png',facecolor=BG); Image.open(O+f'c{k}.png').convert('RGB').save(R+f'{ID}-c{k}.jpg',quality=92); plt.close(fig)


import math
from matplotlib.patches import Circle
MAPS='/home/claude/out/rep30/'
def _px(lat,lon,clat,clon,z=11,PW=1400,PH=700):
    S=256; N=2**z
    def wxy(la,lo):
        x=(lo+180)/360*N*S
        s=math.sin(math.radians(la))
        y=(0.5-math.log((1+s)/(1-s))/(4*math.pi))*N*S
        return x,y
    cx,cy=wxy(clat,clon); x,y=wxy(lat,lon)
    return x-cx+PW/2, y-cy+PH/2
def mapa(n,pag,src,clat,clon,kicker,t1,t2,marca,etiqueta,pie1,pie2):
    fig,ax=base(n,kicker)
    ax.text(66,190,t1,fontfamily=BB,fontsize=80,color=W,va='center')
    ax.text(66,268,t2,fontfamily=BB,fontsize=80,color=G,va='center')
    im=Image.open(MAPS+src).convert('RGB')
    mx,my=_px(marca[0],marca[1],clat,clon)
    side=620
    left=int(max(0,min(1400-side,mx-side/2))); top=int(max(0,min(700-side,my-side/2)))
    rec=im.crop((left,top,left+side,top+side)).resize((940,940),Image.LANCZOS)
    ax.imshow(rec,extent=(70,1010,1000,330),zorder=1)
    ax.add_patch(Rectangle((70,330),940,670,fill=False,ec='#2B4570',lw=3,zorder=3))
    cx=70+(mx-left)/side*940; cy=330+(my-top)/side*670
    ax.add_patch(Circle((cx,cy),26,fill=False,ec=RD,lw=6,zorder=4))
    ax.add_patch(Circle((cx,cy),7,color=RD,zorder=4))
    tw=len(etiqueta)*13+36; lx=min(max(cx-tw/2,80),1000-tw); ly=cy+46
    ax.add_patch(FancyBboxPatch((lx,ly),tw,52,boxstyle='round,pad=0,rounding_size=8',color=RD,lw=0,zorder=5))
    ax.text(lx+tw/2,ly+27,etiqueta,fontfamily=B,fontweight='bold',fontsize=22,color='white',va='center',ha='center',zorder=6)
    ax.text(70,1058,pie1,fontfamily=B,fontweight='bold',fontsize=30,color=W,va='center')
    ax.text(70,1104,pie2,fontfamily=B,fontweight='semibold',fontsize=24,color=M,va='center')
    ax.text(70,1168,'Mapa © colaboradores de OpenStreetMap',fontfamily=B,fontsize=19,color='#7B8FA6',va='center')
    save(fig,n)

fig,ax=base(1,'LA ESTACIÓN DEL FUTURO · PARAGUAY Y ARGENTINA')
for i,(l,c) in enumerate([('DOS REPRESAS',W),('ENTRE PARAGUAY',W),('Y ARGENTINA:',W),('QUÉ SE ACORDÓ',G),('Y QUÉ FALTA',G)]):
    ax.text(66,270+i*128,l,fontfamily=BB,fontsize=80,color=c,va='center')
ax.add_patch(Rectangle((70,840),140,7,color=G))
for i,l in enumerate(['Corpus Christi e Itatí–Itá Corá','sobre el río Paraná']):
    ax.text(70,915+i*60,l,fontfamily=B,fontweight='bold',fontsize=38,color=W,va='center')
ax.text(70,1100,'El número grande circula por todos lados.',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
ax.text(70,1140,'El obstáculo real, casi por ninguno.',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)

fig,ax=base(2,'QUÉ SE DIJO Y QUÉ SE FIRMÓ')
y=title(ax,['HABLARON LOS','CANCILLERES'],size=76,step=88)
cards(ax,[('Rubén Ramírez, canciller paraguayo','Habló de encararlo con una alianza público-privada'),('Pablo Quirno, canciller argentino','"Proyectos muy importantes", sin dar cifras'),('No hay documento firmado','Lo que se firmó en la visita fueron memorandos de gas')],y+60)
save(fig,2)

mapa(3,'3/7','map-corpus.jpg',-27.13,-55.52,'DÓNDE IRÍA · PROYECTO 1','CORPUS','CHRISTI',(-27.145,-55.50),'Zona del proyecto','Sobre el Paraná, entre Misiones e Itapúa.','Aguas arriba de Yacyretá, cerca de Corpus y San Ignacio.')

mapa(4,'4/7','map-itati.jpg',-27.25,-58.28,'DÓNDE IRÍA · PROYECTO 2','ITATÍ','ITÁ CORÁ',(-27.27,-58.24),'Zona del proyecto','Aguas abajo de Yacyretá.','2.000 MW de anteproyecto, según la ficha del INA.')

fig,ax=base(5,'EL OBSTÁCULO NO ES LA PLATA')
ax.text(66,215,'ES UNA LEY',fontfamily=BB,fontsize=92,color=W,va='center')
ax.text(66,310,'DE 1996',fontfamily=BB,fontsize=92,color=G,va='center')
ax.text(540,560,'266.372',fontfamily=BB,fontsize=190,color=RD,va='center',ha='center')
ax.text(540,690,'votos por el NO a Corpus, en 1996',fontfamily=B,fontweight='bold',fontsize=38,color=W,va='center',ha='center')
ax.add_patch(Rectangle((430,742),220,6,color=G))
cards(ax,[('14 de abril de 1996','266.372 por el NO contra 29.204 por el SÍ: el 89 %'),('Ley XI N° 5, antes 3.294','Le dio fuerza de ley a ese resultado'),('Artículo 6 de la Ley IV N° 56','Exige plebiscito previo, obligatorio y vinculante')],800,h=124,gap=22)
ax.text(70,1232,'Datos: Resolución 420/96 del Tribunal Electoral de Misiones y Ley IV N° 56.',fontfamily=B,fontsize=21,color='#7B8FA6',va='center')
save(fig,5)

fig,ax=base(6,'QUÉ SIGNIFICA PARA LA ESTACIÓN')
y=title(ax,['ESTE AÑO','NO TE CAMBIA NADA'],size=66,step=80)
cards(ax,[('No hay obra iniciada ni licitación','Una represa así tarda de cinco a seis años en construirse'),('Es la tercera respuesta en una semana','Gasoducto, gas de Formosa y represas: ninguna arrancó'),('La pregunta útil hoy','Cuánta potencia disponible tenés: preguntale a la ANDE')],y+60)
save(fig,6)

fig,ax=base(7,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'Seguinos para la noticia del sector',fontfamily=B,fontweight='semibold',fontsize=34,color=M,va='center',ha='center')
ax.text(540,870,'todos los días',fontfamily=B,fontweight='semibold',fontsize=34,color=M,va='center',ha='center')
ax.text(540,990,'Enlace en este posteo',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,7)
print('ok')
