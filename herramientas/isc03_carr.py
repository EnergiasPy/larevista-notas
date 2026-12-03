import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/isc03/'; os.makedirs(O,exist_ok=True)
N=7
ID='2026-12-03-isc-diesel-cero-decreto-7298-salto-enero'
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
for i,(l,c) in enumerate([('EL ISC DEL',W),('DIÉSEL ESTÁ',G),('EN CERO',G)]):
    ax.text(66,250+i*132,l,fontfamily=BB,fontsize=104,color=c,va='center')
ax.add_patch(Rectangle((70,700),140,7,color=G))
for i,l in enumerate(['Hasta el 31 de diciembre.','El 1 de enero vuelve entero:','unos G. 680 por litro']):
    ax.text(70,790+i*62,l,fontfamily=B,fontweight='bold',fontsize=40,color=W,va='center')
ax.text(70,1060,'Decreto N° 7298, del 1 de diciembre',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)

fig,ax=base(2,'CÓMO SE MOVIÓ EL IMPUESTO')
y=title(ax,['DE G. 680','A CERO'],size=104,step=118)
cards(ax,[('Hasta el 12/11: G. 680 por litro','Base imponible plena de G. 3.777,78, al 18 %'),('Desde el 13/11: G. 340','El Decreto 7229 bajó la base a la mitad'),('Desde el 1/12: cero','El Decreto 7298 la llevó a 0 % hasta el 31')],y+60)
save(fig,2)

fig,ax=base(3,'EL DATO QUE CAMBIA LA EXPLICACIÓN')
y=title(ax,['LAS DOS BAJAS','LAS PAGÓ EL ISC'],size=68,step=84)
cards(ax,[('13/11: el impuesto libera G. 340','Ese mismo día Petropar baja G. 300'),('1/12: el impuesto libera otros G. 340','Ese mismo día Petropar baja G. 300 otra vez'),('Las fechas y los montos encajan','El costo internacional ayudó, pero la plata salió del fisco')],y+60)
save(fig,3)

fig,ax=base(4,'A QUÉ PRODUCTO ALCANZA')
y=title(ax,['SOLO AL','TIPO III'],size=104,step=118)
cards(ax,[('Es el gasoil más vendido del país','Por eso el impacto se siente en casi toda la red'),('No toca al diésel tipo I','Ni a las naftas: su estructura no cambió'),('Separalos en la planilla','No van a saltar igual en enero')],y+60)
save(fig,4)

fig,ax=base(5,'POR QUÉ IMPORTA EL 1 DE ENERO')
y=title(ax,['VUELVEN','G. 680'],size=104,step=118)
cards(ax,[('De un día para el otro','Si el decreto no se prorroga, vuelve la base plena'),('Es el doble de lo que se venía diciendo','Con el ISC al 50 % lo que volvía eran G. 340'),('Y el 31 también entra el B8','Dos cambios sobre el mismo producto, el mismo día')],y+60)
save(fig,5)

fig,ax=base(6,'QUÉ HACER EN TU ESTACIÓN')
y=title(ax,['EL STOCK DEL 31','ES LA DECISIÓN'],size=62,step=76)
cards(ax,[('Llegá al 31 más cargado que lo habitual','Ese combustible lo comprás sin impuesto'),('Pero no desbordes el tanque','Si prorrogan el cero, quedaste cargado y sin la suba'),('Preparale la explicación al cliente','Un salto de G. 680 sin aviso se lee como abuso')],y+50)
save(fig,6)

fig,ax=base(7,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'Con la cuenta completa del impuesto, litro por litro',fontfamily=B,fontweight='semibold',fontsize=26,color=M,va='center',ha='center')
ax.text(540,990,'Enlace en este posteo',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,7)
print('ok')
