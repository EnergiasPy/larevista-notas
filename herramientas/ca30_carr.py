import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/ca30/'; os.makedirs(O,exist_ok=True)
N=7
ID='2026-11-30-caacupe-70-horas-sin-cisternas-ruta-2-stock-estaciones'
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
for i,(l,c) in enumerate([('70 HORAS',W),('SIN CISTERNAS',G),('EN LA RUTA 2',G)]):
    ax.text(66,300+i*150,l,fontfamily=BB,fontsize=100,color=c,va='center')
ax.add_patch(Rectangle((70,820),140,7,color=G))
for i,l in enumerate(['Del sábado 5 a las 12:00','al martes 8 a las 10:00']):
    ax.text(70,895+i*62,l,fontfamily=B,fontweight='bold',fontsize=42,color=W,va='center')
ax.text(70,1085,'Lo que vendas en Caacupé tiene que estar',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
ax.text(70,1125,'en el tanque antes de ese sábado',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)

fig,ax=base(2,'EL RENGLÓN QUE CASI NADIE LEYÓ')
y=title(ax,['LOS COMBUSTIBLES','ESTÁN NOMBRADOS'],size=66,step=80)
cards(ax,[('Resolución N° 1756 del MOPC','La firmó el ministro Juan Carlos Baruja el 24 de noviembre'),('Prohíbe el transporte de combustibles','Junto con inflamables y explosivos, con todas las letras'),('No se publicó régimen de excepciones','Ni permisos especiales para esas categorías')],y+60)
save(fig,2)

fig,ax=base(3,'EL TRAMO Y LAS HORAS')
y=title(ax,['DÓNDE','Y CUÁNDO'])
big3(ax,y,[('Km 15 al 86,5','de la PY02: de San Lorenzo a Itacurubí'),('Sáb 5, 12:00','arranca la restricción'),('Mar 8, 10:00','se libera el tramo')],fs=60,col=[RD,RD,G])
save(fig,3)

fig,ax=base(4,'QUÉ MÁS QUEDA FUERA')
y=title(ax,['NO SOLO','LAS CISTERNAS'],size=76,step=88)
cards(ax,[('Acoplados y camiones de 16,5 t o más','Más ganado en pie y cargas indivisibles'),('Motos fuera de Caacupé','Desde las 12:00 del lunes 7 hasta las 10:00 del martes'),('Bicicletas fuera de la PY02','Entre San Lorenzo y Eusebio Ayala, desde el domingo 6')],y+60)
save(fig,4)

fig,ax=base(5,'LA CUENTA QUE HAY QUE HACER')
y=title(ax,['DIMENSIONÁ','CONTRA 4 DÍAS'],size=76,step=88)
cards(ax,[('No contra 3','El martes todas las bocas del tramo piden a la vez'),('Última entrega cómoda: viernes 4','El camión tiene que haber salido antes del mediodía del sábado'),('Usá tu día pico del Caacupé anterior','Por cuatro, contra la capacidad útil del tanque')],y+40)
save(fig,5)

fig,ax=base(6,'QUÉ MÁS MUEVE CLIENTES')
y=title(ax,['EL OPERATIVO','TE CAMBIA EL FLUJO'],size=66,step=80)
cards(ax,[('Carril de peregrinos, km 38 al 52,5','Lunes 7 de 16:00 a 06:00: no entra un auto por ese lado'),('Cuatro paradas obligatorias de ómnibus','Km 37,5, km 56, la Terminal y el predio de Lagorã'),('Accesos alternativos habilitados','Atyrá, Azcurra, Tobatí y Piribebuy ven tránsito que no tienen')],y+60)
save(fig,6)

fig,ax=base(7,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'Compartilo con otro operador de la Ruta 2',fontfamily=B,fontweight='semibold',fontsize=30,color=M,va='center',ha='center')
ax.text(540,990,'Enlace en este posteo',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,7)
print('ok')
