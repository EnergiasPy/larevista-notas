import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/re24/'; os.makedirs(O,exist_ok=True)
N=7
ID='2026-12-24-rio-paraguay-iguala-record-1983-9-01-metros-puertos-fuera-de-servicio-villeta-combustible'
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
fig,ax=base(1,'CRECIDA DEL RÍO PARAGUAY')
for i,(l,c_,z) in enumerate([('9,01 METROS',G,164),('EL RÍO IGUALÓ',W,112),('EL RÉCORD DE 1983',W,112)]): ax.text(66,[285,480,622][i],l,fontfamily=BB,fontsize=z,color=c_,va='center')
ax.add_patch(Rectangle((70,740),140,7,color=G))
for i,l in enumerate(['Siete terminales privadas ya están','fuera de servicio']): ax.text(70,830+i*62,l,fontfamily=B,fontweight='bold',fontsize=38,color=W,va='center')
ax.text(70,1060,'Asunción, 24 de diciembre, 17:00',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)
for k,(tag,t,items) in enumerate([
 ('LA CRECIDA',['CINCO METROS','EN 23 DÍAS'],[('1 de diciembre: 3,96 metros','El punto de partida'),('24 de diciembre: 9,01 metros','Igual que el 29 de mayo de 1983'),('Pico: 9,50 a 9,70 metros','Del 26 de diciembre al 5 de enero')]),
 ('30 TERMINALES PRIVADAS',['CUÁLES OPERAN','Y CUÁLES NO'],[('15 operaban','Con normalidad, el jueves a la mañana'),('3 operaban a medias','Con parte de su actividad'),('7 no podían operar','En Mariano Roque Alonso hay puertos inundados'),('5, sin información','El informe no las detalla')]),
 ('ADÓNDE VA LA CARGA',['VILLETA,','AL LÍMITE'],[('Villeta: 50 a 60 centímetros','Es el margen que le queda al muelle'),('Pilar: casi 2 metros','La última opción'),('El riesgo: demoras y costos','Por congestión y buques en espera')]),
 ('¿Y EL COMBUSTIBLE?',['LO QUE SE SABE','Y LO QUE NO'],[('No se anunciaron cortes ni cupos','Hasta esta tarde'),('¿Cerró alguna de combustible?','El informe no lo dice'),('¿Para cuántos días hay stock?','No encontramos una cifra pública')]),
 ('PARA TU ESTACIÓN',['ESTA NOCHE','Y MAÑANA'],[('Medí los tanques antes de cerrar','Y anotá los días por producto'),('Teléfono de guardia a mano','El de tu distribuidora'),('¿Zona baja? Mirá el agua','Revisá tapas y bocas de carga'),('Si entra agua, no despaches','Cortá la energía desde un lugar seco')])]):
    fig,ax=base(k+2,tag); y=title(ax,t,size=92,step=108); cards(ax,items,y+50); save(fig,k+2)
fig,ax=base(7,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'¿Cómo está el agua en tu zona?',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center',ha='center')
ax.text(540,990,'Link en la bio',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,7); print('ok')
