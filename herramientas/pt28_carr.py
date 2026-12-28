import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/pt28/'; os.makedirs(O,exist_ok=True)
N=5
ID='2026-12-28-rio-paraguay-9-20-metros-75-por-ciento-puertos-fuera-de-servicio-cafym-combustible-villeta'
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
fig,ax=base(1,'RÍO PARAGUAY · PUERTOS')
for i,(l,c_,z) in enumerate([('9,20 METROS',G,150),('A 30 CM DEL UMBRAL',W,104),('DE LOS PUERTOS',W,104)]): ax.text(66,[285,455,580][i],l,fontfamily=BB,fontsize=z,color=c_,va='center')
ax.add_patch(Rectangle((70,690),140,7,color=G))
for i,l in enumerate(['Con 9,50 m, el 75 % podría','quedar fuera de servicio']): ax.text(70,780+i*62,l,fontfamily=B,fontweight='bold',fontsize=38,color=W,va='center')
ax.text(70,1060,'Asunción · domingo 27 de diciembre, 18:30',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)
for k,(tag,t,items) in enumerate([
 ('LOS NÚMEROS',['DÓNDE ESTÁ','EL RÍO'],[('Asunción: 9,20 m','Récord histórico, según la ANNP'),('Pronóstico: 9,60 m','Entre fin de diciembre y la primera semana de enero'),('Umbral de los armadores: 9,50 a 9,70 m','Cerca del 75 % de los puertos, en riesgo'),('Villeta: pronóstico de unos 9,40 m','Es el puerto que hoy concentra la carga')]),
 ('EL COMBUSTIBLE',['TRES CAMINOS','EXIGIDOS A LA VEZ'],[('Los puertos de llegada','Con el margen que se achica'),('La hidrovía','Navegación suspendida en el Paraná'),('La ruta por tierra','Falcón–Clorinda, cerrado'),('Sin faltantes informados','Ni cupos ni demoras, hasta esta mañana')]),
 ('PARA TU ESTACIÓN',['QUÉ HACER','HOY'],[('Preguntá de qué terminal sale tu producto','Y si esa terminal sigue operando'),('Medí los tanques','Pensando en el feriado del 1 de enero'),('Pedí lo normal','Si todos adelantan, el faltante se arma solo'),('Zona baja: mirá el río de tu ciudad','Con agua en la playa no se despacha')])]):
    fig,ax=base(k+2,tag); y=title(ax,t,size=84,step=100); cards(ax,items,y+50); save(fig,k+2)
fig,ax=base(5,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'Compartilo con otro operador',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center',ha='center')
ax.text(540,990,'Link en la bio',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,5); print('ok')
