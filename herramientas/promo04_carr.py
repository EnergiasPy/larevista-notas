import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/promo04/'; os.makedirs(O,exist_ok=True)
N=7
ID='2026-12-04-petropar-descuento-500-naftas-caacupe-margen-estacion'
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

fig,ax=base(1,'MERCADO Y PRECIOS · PARAGUAY')
for i,(l,c) in enumerate([('G. 500 MENOS',W),('EN LAS NAFTAS',G),('HASTA EL DOMINGO',G)]):
    ax.text(66,250+i*132,l,fontfamily=BB,fontsize=86,color=c,va='center')
ax.add_patch(Rectangle((70,700),140,7,color=G))
for i,l in enumerate(['Petropar, del viernes 4','al domingo 6, en','estaciones adheridas']):
    ax.text(70,790+i*62,l,fontfamily=B,fontweight='bold',fontsize=40,color=W,va='center')
ax.text(70,1060,'El diésel no entra en la promoción',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)

fig,ax=base(2,'CÓMO QUEDA LA PIZARRA')
y=title(ax,['LAS TRES','NAFTAS'],size=104,step=118)
cards(ax,[('Kape 88: G. 6.190','desde G. 6.690'),('Oikoite 93: G. 6.690','desde G. 7.190'),('Aratiri 97: G. 8.190','desde G. 8.690')],y+60)
save(fig,2)

fig,ax=base(3,'EL NÚMERO QUE IMPORTA')
y=title(ax,['7,5 %','CONTRA 7,2 %'],size=86,step=104)
cards(ax,[('G. 500 sobre la Kape 88 es el 7,5 %','del precio del litro'),('El margen de la estación es 7,2 %','lo confirmó Apesa a Energías LATAM'),('En la nafta más vendida','el descuento es más grande que el margen')],y+50)
save(fig,3)

fig,ax=base(4,'LO QUE TODAVÍA NO SE SABE')
y=title(ax,['QUIÉN PONE','LOS G. 500'],size=86,step=104)
cards(ax,[('Rige en "estaciones adheridas"','El listado se consulta por el QR oficial'),('No se informó si lo absorbe la estatal','ni si lo comparte con el operador'),('Tampoco si hay tope de litros','por carga o por vehículo')],y+50)
save(fig,4)

fig,ax=base(5,'POR QUÉ JUSTO AHORA')
y=title(ax,['EL FIN DE','SEMANA DE','CAACUPÉ'],size=76,step=92)
cards(ax,[('Es el de más tránsito del año','Y la promoción arranca el día anterior al corte'),('Mañana 12:00: cierra la Ruta 2','Sin cisternas hasta el martes 8 a las 10:00'),('Enfrente más barato y vos sin reponer','Las dos cosas suman en la misma dirección')],y+40)
save(fig,5)

fig,ax=base(6,'QUÉ HACER EN TU ESTACIÓN')
y=title(ax,['NO IGUALES','LOS G. 500'],size=86,step=104)
cards(ax,[('En la Kape 88 es vender bajo costo','Mové otra palanca: tienda, lavadero, café'),('Fijate si hay una boca adherida cerca','Si no la hay, el descuento no te toca'),('El diésel no entró: ahí está tu margen','Asegurá ese volumen antes del mediodía')],y+50)
save(fig,6)

fig,ax=base(7,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'Con la cuenta completa del descuento y el margen',fontfamily=B,fontweight='semibold',fontsize=26,color=M,va='center',ha='center')
ax.text(540,990,'Enlace en este posteo',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,7)
print('ok')
