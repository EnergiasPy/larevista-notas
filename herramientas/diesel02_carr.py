import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/diesel02/'; os.makedirs(O,exist_ok=True)
N=7
ID='2026-12-02-precio-diesel-paraguay-shell-brecha-petropar-camioneros'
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
for i,(l,c) in enumerate([('SHELL IGUALÓ',W),('A PETROPAR',G),('EL MISMO DÍA',G)]):
    ax.text(66,250+i*132,l,fontfamily=BB,fontsize=96,color=c,va='center')
ax.add_patch(Rectangle((70,660),140,7,color=G))
for i,l in enumerate(['Los dos quedaron','en G. 8.685 por litro:','no hay brecha']):
    ax.text(70,760+i*62,l,fontfamily=B,fontweight='bold',fontsize=40,color=W,va='center')
ax.text(70,1060,'En noviembre la brecha tardó días en cerrarse.',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
ax.text(70,1100,'Esta vez casi no hubo ventana',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)

fig,ax=base(2,'CÓMO QUEDÓ LA PIZARRA DEL DIÉSEL')
y=title(ax,['LOS PRECIOS','DE HOY'],size=104,step=118)
cards(ax,[('Petropar Diésel Porã: G. 8.685','Bajó G. 300 por litro el martes 1 de diciembre'),('Shell Evolux Diésel: G. 8.685','El mismo precio que la estatal, confirmado por la empresa'),('Petropar Mbarete: G. 11.095','También con G. 300 menos por litro')],y+60)
save(fig,2)

fig,ax=base(3,'LO QUE CAMBIÓ RESPECTO DE NOVIEMBRE')
y=title(ax,['LA VELOCIDAD,','NO EL MONTO'],size=80,step=96)
cards(ax,[('El 13/11 los privados tardaron días','Cada uno con su monto y su fecha de aplicación'),('Esta vez el primero igualó el mismo día','Anuncio a media mañana, precio nuevo por la tarde'),('Esos días eran tu colchón','Quien contaba con dos o tres días se quedó sin margen')],y+60)
save(fig,3)

fig,ax=base(4,'NO TODAS LAS BAJAS SON IGUALES')
y=title(ax,['UNA LA PAGÓ','EL IMPUESTO'],size=88,step=104)
cards(ax,[('La del 13/11: la financió el ISC','La base imponible pasó de G. 3.777 a G. 1.888'),('Son unos G. 340 por litro de alivio','Según los cálculos del gremio de camioneros'),('La del martes 1 no: fue costo y cambio','Alliana lo ató a los precios internacionales')],y+60)
save(fig,4)

fig,ax=base(5,'LA FECHA QUE HAY QUE ANOTAR')
y=title(ax,['EL 31 VUELVEN','G. 340'],size=92,step=108)
cards(ax,[('Vence el ISC reducido del gasoil','Y lo que vuelve no son G. 300, son cerca de G. 340'),('De un día para el otro','Sobre un precio que viene de bajar dos veces'),('Vas a tener que explicarlo','Al mismo cliente que hoy te felicita por el precio')],y+60)
save(fig,5)

fig,ax=base(6,'QUÉ HACER EN TU ESTACIÓN')
y=title(ax,['TRES COSAS,','ESTA SEMANA'],size=88,step=104)
cards(ax,[('Revisá tu pizarra hoy, no el viernes','Con el primer privado igualando, el que no bajó se ve caro'),('Mirá cuánto bajó TU costo de reposición','Cadipac habla de G. 250 y Petropar movió G. 300'),('Si igualás sin que te bajen, pagás vos','La diferencia sale de tu margen, no del precio de compra')],y+60)
save(fig,6)

fig,ax=base(7,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'Con el pliego completo de los camioneros',fontfamily=B,fontweight='semibold',fontsize=30,color=M,va='center',ha='center')
ax.text(540,990,'Enlace en este posteo',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,7)
print('ok')
