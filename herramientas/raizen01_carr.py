import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/raizen01/'; os.makedirs(O,exist_ok=True)
N=7
ID='2026-12-01-raizen-se-va-paraguay-shell-invira-accionistas-locales'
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
for i,(l,c) in enumerate([('RAÍZEN SE VA',W),('DE PARAGUAY',G)]):
    ax.text(66,300+i*150,l,fontfamily=BB,fontsize=104,color=c,va='center')
ax.add_patch(Rectangle((70,660),140,7,color=G))
for i,l in enumerate(['La red Shell queda en manos','de sus accionistas locales','y sigue operando bajo licencia']):
    ax.text(70,760+i*62,l,fontfamily=B,fontweight='bold',fontsize=40,color=W,va='center')
ax.text(70,1060,'Cambió de dueño el segundo emblema del país',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
ax.text(70,1100,'por volumen de litros vendidos',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)

fig,ax=base(2,'LO QUE PASÓ')
y=title(ax,['VENDIÓ EL','27,4 % FINAL'],size=92,step=106)
cards(ax,[('USD 60 millones, en efectivo','Era la parte que todavía conservaba de la operación'),('Compraron los hermanos Ortega Echeverría','Miguel Ángel y Luis, que ya eran accionistas de la firma'),('Se anunció el lunes 30 de noviembre','En la comunicación de Raízen al mercado')],y+60)
save(fig,2)

fig,ax=base(3,'LO QUE NO CAMBIA')
y=title(ax,['LA MARCA','Y EL CEO'],size=104,step=118)
cards(ax,[('Shell sigue en Paraguay','Con su red operada bajo licencia y los mismos estándares'),('Invira es la nueva licenciataria','A través de ella continúa la operación en el país'),('Néstor Visendaz sigue como CEO','Continuidad con clientes, aliados y operadores de la red')],y+60)
save(fig,3)

fig,ax=base(4,'CÓMO FUE LA SALIDA')
y=title(ax,['ESCALONADA,','EN CINCO AÑOS'],size=76,step=92)
cards(ax,[('Nov 2021: entra con el 50 %','USD 121,9 M por Barcos y Rodados: Shell vuelve tras 15 años'),('2025: baja a 42,5 % y después a 35 %','Desde la renegociación con sus socios de fines de 2024'),('Nov 2026: vende el 27,4 % que le quedaba','Y queda afuera de la operación paraguaya')],y+60)
save(fig,4)

fig,ax=base(5,'POR QUÉ SE VA')
y=title(ax,['POR DEUDA,','NO POR PARAGUAY'],size=70,step=86)
cards(ax,[('Vendió la Argentina por USD 1.420 M','Menos de tres meses antes, y Shell también quedó allá'),('Deuda neta de R$ 55.700 millones','Al cierre de septiembre, según sus propios números'),('Reestructuración que cierra en diciembre','Está desinvirtiendo en la región para ordenar su capital')],y+60)
save(fig,5)

fig,ax=base(6,'SI SOS ABANDERADO SHELL')
y=title(ax,['TRES COSAS','PARA ESTA SEMANA'],size=70,step=86)
cards(ax,[('Pedí por escrito que siguen los contratos','Abanderamiento, plazos y condiciones comerciales vigentes'),('Preguntá por el plazo de la licencia','Es lo que ni la compañía ni el mercado aclararon'),('Y si cambia algo en el suministro','La otra pregunta que quedó sin responder')],y+60)
save(fig,6)

fig,ax=base(7,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'Con los números de la operación, uno por uno',fontfamily=B,fontweight='semibold',fontsize=30,color=M,va='center',ha='center')
ax.text(540,990,'Enlace en este posteo',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,7)
print('ok')
