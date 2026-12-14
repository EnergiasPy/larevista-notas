import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/ap14/'; os.makedirs(O,exist_ok=True)
N=7
ID='2026-12-14-costo-del-apagon-paraguay-entre-24-y-307-millones-aper-calculo'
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









fig,ax=base(1,'ECONOMÍA · PARAGUAY')
for i,(l,c_) in enumerate([('EL APAGÓN:',W),('¿USD 47 O',G),('307 MILLONES?',G)]):
    ax.text(66,250+i*132,l,fontfamily=BB,fontsize=104,color=c_,va='center')
ax.add_patch(Rectangle((70,700),140,7,color=G))
for i,l in enumerate(['Dos cálculos privados,','dos cifras muy distintas']):
    ax.text(70,790+i*62,l,fontfamily=B,fontweight='bold',fontsize=38,color=W,va='center')
ax.text(70,1060,'Qué mide cada uno y por qué no coinciden',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)
for k,(tag,t,items) in enumerate([
 ('CÁLCULO 1 · ESTA REVISTA',['USD 24 A 47','MILLONES'],[('Actividad perdida en Asunción y Central','Parte del PIB de la zona'),('1,3 días de toda la zona a oscuras','Con los datos de la ANDE'),('Sin daños ni mercadería','Ni gasoil de generadores')]),
 ('CÁLCULO 2 · APER',['USD 156 A 307','MILLONES'],[('Hecho con el Monitor VBC','Herramienta de una consultora privada'),('53 GWh sin entregar en 3 días','Según la asociación'),('No publicó la fórmula','Ni qué incluye cada monto')]),
 ('POR QUÉ NO COINCIDEN',['NO MIDEN','LO MISMO'],[('APER: USD 2,9 a 5,8 por kWh','Por cada kWh que no llegó'),('Esta revista: USD 0,45 a 0,89','Sobre los mismos 53 GWh'),('Cortar la luz cuesta más que la tarifa','Daños, mercadería, producción')]),
 ('UN TECHO DE REFERENCIA',['USD 96','MILLONES'],[('Toda la zona parada 1,3 días','Pérdida máxima de producción'),('Lo que pase de ahí','Son daños, mercadería y otros costos'),('68.000 clientes sin luz','El domingo a las 18, según la ANDE')]),
 ('QUÉ SIGNIFICA PARA LA ESTACIÓN',['TU NÚMERO','ES EL QUE VALE'],[('Horas sin red y litros sin vender','Más tienda y gasoil del generador'),('El respaldo se compara con un corte','No con la factura de luz'),('Ante cada cifra, pedí el método','Qué incluye antes de usarla')])]):
    fig,ax=base(k+2,tag)
    y=title(ax,t,size=92,step=108)
    cards(ax,items,y+50)
    save(fig,k+2)
fig,ax=base(7,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'Compartila con otro operador',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center',ha='center')
ax.text(540,990,'Link en la bio',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,7)
print('ok')
