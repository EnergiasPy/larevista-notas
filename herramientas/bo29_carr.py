import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/bo29/'; os.makedirs(O,exist_ok=True)
N=7
ID='2026-11-29-paro-bolivia-lunes-frontera-chaco-infante-rivarola'
def rb(ax,x,y,w,h,c,r=14): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
def base(n, kicker):
    fig=plt.figure(figsize=(10.8,13.5),dpi=100,facecolor=BG); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1080); ax.set_ylim(1350,0); ax.axis('off')
    for i,c in enumerate(['#D52B1E','#F9E300','#007934']): ax.add_patch(Rectangle((0,i*7),1080,7,color=c))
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

fig,ax=base(1,'LA ESTACIÓN DEL FUTURO · BOLIVIA')
for i,(l,c) in enumerate([('NO HUBO',W),('DIÁLOGO:',W),('BOLIVIA PARA',G),('DESDE EL LUNES',G)]):
    ax.text(66,280+i*142,l,fontfamily=BB,fontsize=96,color=c,va='center')
ax.add_patch(Rectangle((70,830),140,7,color=G))
for i,l in enumerate(['La reunión de las 10:00 en La Paz','no se instaló']):
    ax.text(70,905+i*62,l,fontfamily=B,fontweight='bold',fontsize=40,color=W,va='center')
ax.text(70,1095,'El paro arranca a las 00:00 del lunes 30',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)

fig,ax=base(2,'QUÉ PASÓ ESTE DOMINGO')
y=title(ax,['LA MESA NO','SE INSTALÓ'],size=80,step=90)
cards(ax,[('El Gobierno convocó a las 10:00','En el Ministerio de Obras Públicas, en La Paz'),('Los choferes pusieron dos condiciones','Abrogar el decreto 5716 y retirar el precio de la ANH'),('Ninguna fue aceptada','La reunión iba a explicar el precio, no a revertirlo')],y+60)
save(fig,2)

fig,ax=base(3,'EL NÚMERO')
y=title(ax,['CUÁNTO','SUBIÓ'])
big3(ax,y,[('20,57','bolivianos por litro desde el 24 de noviembre'),('+14,6 %','en una sola noche, desde Bs 17,95'),('USD 1,75','el litro, al tipo de cambio oficial')],fs=64,col=[RD,RD,RD])
save(fig,3)

fig,ax=base(4,'LO QUE CASI NADIE ESTÁ MIRANDO')
y=title(ax,['EL PRECIO SE','RECALCULA','CADA SEMANA'],size=72,step=84)
cards(ax,[('Ya no es un número, es una fórmula','El decreto 5716 la fijó; el cálculo lo hace la ANH'),('Mira cinco cosas','Precio internacional, logística, inspección, cambio e impuestos'),('El lunes puede dar otro precio','YPFB dice que la tendencia internacional va a la baja')],y+40)
save(fig,4)

fig,ax=base(5,'IMPORTANTE')
y=title(ax,['EL PARO','NO ES TOTAL'],size=80,step=90)
cards(ax,[('No es un cierre de fronteras','Es un paro de transporte: sin bloqueos anunciados'),('Los micros de Santa Cruz no paran','Funcionan con normalidad el lunes'),('Sí para el transporte pesado','Federado cruceño, El Alto e interprovincial de La Paz')],y+60)
save(fig,5)

fig,ax=base(6,'QUÉ SIGNIFICA PARA LA ESTACIÓN')
y=title(ax,['LA FRONTERA,','AL REVÉS'])
big3(ax,y,[('USD 1,75','el diésel en Bolivia, contra USD 1,40 acá'),('Infante Rivarola','el paso del Chaco, con menos carga si el paro dura'),('Ojo: no es estructural','si la fórmula baja, la brecha se cierra sola')],fs=56,col=[RD,W,G])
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
