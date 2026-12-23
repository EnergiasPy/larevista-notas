import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/cc23/'; os.makedirs(O,exist_ok=True)
N=7
ID='2026-12-23-catastrofe-climatica-paraguay-decreto-7387-que-cambia-estaciones-de-servicio-120-dias-rio-paraguay'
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
fig,ax=base(1,'')
im=Image.open(R+ID+'-conferencia.jpg'); ax.imshow(im,extent=(0,1080,21+1080*im.height/im.width,21),zorder=1); ax.set_xlim(0,1080); ax.set_ylim(1350,0)
ax.text(1062,762,'Foto: Presidencia de la República',fontfamily=B,fontsize=16,color=W,va='center',ha='right',zorder=3,bbox=dict(facecolor=BG,alpha=.75,lw=0,pad=5))
ax.add_patch(Rectangle((66,822),230,46,color=RD)); ax.text(181,846,'URGENTE',fontfamily=BC,fontweight='bold',fontsize=30,color=W,va='center',ha='center')
ax.text(66,945,'CATÁSTROFE CLIMÁTICA',fontfamily=BB,fontsize=97,color=W,va='center'); ax.text(66,1057,'EN TODO EL PAÍS',fontfamily=BB,fontsize=97,color=G,va='center')
ax.text(70,1165,'Rige por 120 días. Qué cambia para tu estación',fontfamily=B,fontweight='bold',fontsize=34,color=W,va='center')
save(fig,1)
fig,ax=base(2,'EL DECRETO')
im=Image.open(R+ID+'-decreto.jpg').convert('RGB'); hh=940*im.height/im.width; ax.imshow(im,extent=(70,1010,170+hh,170),zorder=1); ax.set_xlim(0,1080); ax.set_ylim(1350,0)
ax.text(70,170+hh+90,'DECRETO 7387 · 23 DE DICIEMBRE',fontfamily=BB,fontsize=66,color=W,va='center')
ax.text(70,170+hh+165,'120 días, en todo el territorio nacional.',fontfamily=B,fontweight='semibold',fontsize=31,color=M,va='center')
save(fig,2)
for k,(tag,t,items) in enumerate([
 ('QUÉ HABILITA EL DECRETO',['LAS FUERZAS','ARMADAS AYUDAN'],[('Rescates, traslados y refugios','Con todos sus medios'),('Centro de comando único','Junta a la SEN, gobernaciones y municipios'),('Defensas y despeje de caminos','Obras de emergencia')]),
 ('QUÉ NO ES',['TU ESTACIÓN','SIGUE ABIERTA'],[('No es un estado de excepción','No restringe derechos'),('No autoriza usar bienes privados','Tampoco compras por excepción'),('El combustible es esencial','Está entre los servicios a proteger')]),
 ('EL RÍO',['EL PICO','VA A LLEGAR'],[('Hoy: 8,82 metros en Asunción','Récord: 9,01 metros, en 1983'),('Pico: 9,50 a 9,70 metros','Del 26 de diciembre al 5 de enero'),('Fin de semana: 100 a 150 mm','Pueden subir más el nivel')]),
 ('PARA TU ESTACIÓN',['HACELO','HOY'],[('Confirmá tus pedidos hasta el 5/1','Preguntá por qué ruta y qué puerto'),('Revisá tapas, sumps y tableros','Y el agua de fondo, todos los días'),('Dejá un teléfono de guardia','Por si te piden combustible de urgencia')])]):
    fig,ax=base(k+3,tag); y=title(ax,t,size=92,step=108); cards(ax,items,y+50); save(fig,k+3)
fig,ax=base(7,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'Compartilo con otro operador',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center',ha='center')
ax.text(540,990,'Link en la bio',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,7); print('ok')
