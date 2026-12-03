import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/margen03/'; os.makedirs(O,exist_ok=True)
N=7
ID='2026-12-03-margen-estaciones-72-yambay-apesa-diesel'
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

fig,ax=base(1,'LA ESTACIÓN DEL FUTURO · PARAGUAY')
for i,(l,c) in enumerate([('EL MARGEN',W),('NO SE MOVIÓ.',G),('LA GANANCIA SÍ',G)]):
    ax.text(66,250+i*132,l,fontfamily=BB,fontsize=96,color=c,va='center')
ax.add_patch(Rectangle((70,700),140,7,color=G))
for i,l in enumerate(['Apesa confirma que sigue','en 7,2 %. Pero por litro','entran G. 43 menos']):
    ax.text(70,790+i*62,l,fontfamily=B,fontweight='bold',fontsize=40,color=W,va='center')
ax.text(70,1060,'Víctor Yambay, presidente de Apesa, a Energías LATAM',fontfamily=B,fontweight='semibold',fontsize=25,color=M,va='center')
save(fig,1)

fig,ax=base(2,'LO QUE DIJO APESA')
y=title(ax,['SIGUE EN','7,2 %'],size=104,step=118)
cards(ax,[('"Nuestros márgenes siguen en 7,2"','"No se han tocado", dijo Víctor Yambay'),('Nadie le recortó el margen al operador','Las dos rebajas no salieron de ahí'),('Pero el margen es un porcentaje','Si el precio baja, lo que entra por litro baja')],y+60)
save(fig,2)

fig,ax=base(3,'LA CUENTA, SOBRE EL DIÉSEL PORÃ')
y=title(ax,['DE G. 668','A G. 625'],size=104,step=118)
cards(ax,[('Antes del 13/11: el litro, G. 9.285','El 7,2 % de eso son G. 668 por litro'),('Hoy: el litro, G. 8.685','El mismo 7,2 % son G. 625 por litro'),('Diferencia: G. 43 por litro','Un 6,5 % menos de margen, sin tocar nada')],y+60)
save(fig,3)

fig,ax=base(4,'CUÁNTOS LITROS HAY QUE RECUPERAR')
y=title(ax,['VENDER','6,9 % MÁS'],size=90,step=108)
cards(ax,[('Es lo que hace falta para ganar igual','Sobre los litros que vendías en octubre'),('Octubre ya venía 12,9 % abajo','Y el gasoil tipo III, 15,1 % abajo'),('Hay que recuperar eso y encima sumar','No es imposible, pero no pasa en una semana')],y+50)
save(fig,4)

fig,ax=base(5,'POR QUÉ CAYÓ LA VENTA')
y=title(ax,['NO ES EL','PRECIO'],size=104,step=118)
cards(ax,[('"Reflejan el estado de la microeconomía"','Más "lluvias constantes", dice Yambay'),('Si la caída es de actividad y de clima','Bajar el precio no la revierte sola'),('Y una baja general no trae clientes','Shell igualó a Petropar el mismo día')],y+60)
save(fig,5)

fig,ax=base(6,'QUÉ HACER EN TU ESTACIÓN')
y=title(ax,['MIRÁ LOS','GUARANÍES'],size=90,step=108)
cards(ax,[('Multiplicá los G. 43 por tus litros','Ese es el número real que te falta este mes'),('Prudencia con la compra y la caja','"Va a ser un fin de año con retracción"'),('El precio bajo libera capital de trabajo','El mismo tanque inmoviliza menos plata')],y+50)
save(fig,6)

fig,ax=base(7,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'Con la entrevista completa a Víctor Yambay',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center',ha='center')
ax.text(540,990,'Enlace en este posteo',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,7)
print('ok')
