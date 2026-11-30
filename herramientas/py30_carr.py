import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/py30/'; os.makedirs(O,exist_ok=True)
N=7
ID='2026-11-30-volvera-a-bajar-el-combustible-paraguay-petropar-alliana'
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
for i,(l,c) in enumerate([('¿VUELVE',W),('A BAJAR EL',W),('COMBUSTIBLE?',G)]):
    ax.text(66,300+i*150,l,fontfamily=BB,fontsize=100,color=c,va='center')
ax.add_patch(Rectangle((70,820),140,7,color=G))
for i,l in enumerate(['Petropar, en la mira','esta semana']):
    ax.text(70,895+i*62,l,fontfamily=B,fontweight='bold',fontsize=42,color=W,va='center')
ax.text(70,1085,'Qué se dijo, qué falta confirmar y qué hacer',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
ax.text(70,1125,'con el stock esta semana',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)

fig,ax=base(2,'QUÉ SE DIJO')
y=title(ax,['LA PUERTA','QUEDÓ ABIERTA'],size=76,step=88)
cards(ax,[('"No va a ser la última"','Dijo el presidente Alliana sobre la rebaja del gas'),('Anuncios para el lunes o el martes','Es lo que se informó el viernes, sin más detalle'),('Nada confirmado todavía','Ni productos, ni monto, ni fecha de aplicación')],y+60)
save(fig,2)

fig,ax=base(3,'LO ÚNICO CONFIRMADO')
y=title(ax,['BAJÓ','EL GAS'])
big3(ax,y,[('G. 600','menos por kilo del Ñande Gas de Petropar'),('G. 6.000','menos en una garrafa de 10 kilos'),('Rige desde el viernes','la baja ya está aplicada')],fs=62,col=[G,G,W])
save(fig,3)

fig,ax=base(4,'EL ANTECEDENTE')
y=title(ax,['QUÉ PASÓ EL','13 DE NOVIEMBRE'],size=72,step=84)
cards(ax,[('Petropar bajó G. 300 por litro','Las tres naftas y el diésel, el mismo día'),('Se recortó a la mitad el ISC del diésel','Por decreto, una medida temporal'),('Los privados acompañaron después','Cada emblema con su monto y su fecha')],y+60)
save(fig,4)

fig,ax=base(5,'LOS PRECIOS DE PETROPAR HOY')
y=title(ax,['CUÁNTO','CUESTA'])
big3(ax,y,[('G. 8.985','el litro de diésel Porã'),('G. 6.690','la nafta Kape 88; la Oikoite 93, G. 7.190'),('G. 8.690','la Aratiri 97')],fs=62,col=[G,W,W])
save(fig,5)

fig,ax=base(6,'QUÉ SIGNIFICA PARA LA ESTACIÓN')
y=title(ax,['TRES COSAS','PARA HACER HOY'],size=76,step=88)
cards(ax,[('No adelantes una compra grande','Si cargás caro y baja el miércoles, perdés el margen'),('Preguntá hoy a tu distribuidora','Qué hace tu emblema si Petropar mueve el precio'),('Mirá el calendario completo','Feriado el 7 de diciembre y el ISC vence el 31')],y+60)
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
