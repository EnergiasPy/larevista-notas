import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/stock03/'; os.makedirs(O,exist_ok=True)
N=7
ID='2026-12-03-stock-caacupe-31-diciembre-dos-compras-lineas-credito'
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
for i,(l,c) in enumerate([('DOS COMPRAS',W),('DE STOCK,',G),('UNA SOLA LÍNEA',G)]):
    ax.text(66,250+i*132,l,fontfamily=BB,fontsize=92,color=c,va='center')
ax.add_patch(Rectangle((70,700),140,7,color=G))
for i,l in enumerate(['Caacupé y el 31 de diciembre','empujan a cargar más.','Las dos salen del mismo bolsillo']):
    ax.text(70,790+i*62,l,fontfamily=B,fontweight='bold',fontsize=38,color=W,va='center')
ax.text(70,1060,'La última entrega cómoda es mañana viernes',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)

fig,ax=base(2,'LA PRIMERA FECHA')
y=title(ax,['VIERNES 4','ES EL LÍMITE'],size=86,step=104)
cards(ax,[('Del sábado 5 al martes 8 no entran cisternas','En la PY02, del km 15 al km 86,5'),('El camión tiene que salir antes del mediodía','Por eso la última entrega cómoda es mañana'),('Dimensioná contra cuatro días, no tres','El martes todas las bocas piden reposición juntas')],y+50)
save(fig,2)

fig,ax=base(3,'LA SEGUNDA FECHA')
y=title(ax,['31 DIC','VUELVE EL ISC'],size=86,step=104)
cards(ax,[('Hoy el gasoil tipo III no paga ISC','El Decreto 7298 lo dejó en cero hasta el 31'),('El 1 de enero vuelven unos G. 680 por litro','Si el Gobierno no lo prorroga'),('Lo que esté en el tanque esa noche','Se compró sin impuesto y se vende con él')],y+50)
save(fig,3)

fig,ax=base(4,'LO QUE CAMBIÓ A FAVOR')
y=title(ax,['CARGAR','CUESTA MENOS'],size=78,step=96)
cards(ax,[('El litro pasó de G. 9.285 a G. 8.685','Dos bajas de G. 300 en tres semanas'),('Cada 10.000 litros, G. 6 millones menos','De plata parada en el tanque'),('Para una boca que carga varias veces eso','No es un detalle menor')],y+50)
save(fig,4)

fig,ax=base(5,'LO QUE CAMBIÓ EN CONTRA')
y=title(ax,['LAS LÍNEAS','TOPEADAS'],size=90,step=108)
cards(ax,[('"Las líneas de créditos, todas topeadas"','Víctor Yambay, presidente de Apesa'),('"Cada vez debés meter más plata"','Para el stock en tanque y las ventas a crédito'),('No es un problema de margen','Es un problema de disponibilidad')],y+50)
save(fig,5)

fig,ax=base(6,'QUÉ HACER EN TU ESTACIÓN')
y=title(ax,['SI HAY QUE','ELEGIR'],size=90,step=108)
cards(ax,[('Sumá las dos compras, no una por una','Y comparalas con la línea que te queda'),('Si tenés que elegir, gana Caacupé','Es venta segura; la del 31 es una apuesta'),('Confirmá el pedido hoy y hablá al banco','Pedir aire entre Navidad y Año Nuevo es tarde')],y+50)
save(fig,6)

fig,ax=base(7,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'Con la cuenta de las dos compras de diciembre',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center',ha='center')
ax.text(540,990,'Enlace en este posteo',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,7)
print('ok')
