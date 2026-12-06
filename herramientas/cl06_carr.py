import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/cl06/'; os.makedirs(O,exist_ok=True)
N=7
ID='2026-12-06-chile-estaciones-servicio-descuentos-bancos-apps-precio-ley'
def rb(ax,x,y,w,h,c,r=14): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
def base(n, kicker):
    fig=plt.figure(figsize=(10.8,13.5),dpi=100,facecolor=BG); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1080); ax.set_ylim(1350,0); ax.axis('off')
    for i,c in enumerate(['#0039A6','#FFFFFF','#D52B1E']): ax.add_patch(Rectangle((0,i*7),1080,7,color=c))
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



fig,ax=base(1,'REGIÓN · CHILE')
for i,(l,c_) in enumerate([('CHILE:',W),('LA PIZARRA ESTÁ',W),('EN EL CELULAR',G)]):
    ax.text(66,250+i*132,l,fontfamily=BB,fontsize=96,color=c_,va='center')
ax.add_patch(Rectangle((70,700),140,7,color=G))
for i,l in enumerate(['Con el precio topeado por ley,','las estaciones compiten con','descuentos de bancos y apps']):
    ax.text(70,790+i*62,l,fontfamily=B,fontweight='bold',fontsize=38,color=W,va='center')
ax.text(70,1060,'Qué puede aprender una estación paraguaya',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)
fig,ax=base(2,'EL PRECIO')
y=title(ax,['LO MARCA','LA LEY'],size=96,step=112)
cards(ax,[('Ley 21.857: tope a las subas','Hasta el 7 de abril de 2027'),('Desde el 3/12, gasolinas $ 33,5 menos','Por litro, en 93 y 97, según ENAP'),('En Santiago, la 93 a unos $ 1.490','Diferencias chicas entre cadenas')],y+50)
save(fig,2)
fig,ax=base(3,'LA COMPETENCIA')
y=title(ax,['UN DESCUENTO','POR DÍA'],size=90,step=108)
cards(ax,[('Lunes: $ 100 a 150 por litro','Copec y Aramco con bancos'),('Martes y jueves: hasta $ 200','Aramco con Hites, Shell con Scotiabank'),('Sábado: $ 300 por litro','Shell con la prepago de Los Héroes')],y+50)
save(fig,3)
fig,ax=base(4,'LO QUE COMPRAN LAS CADENAS')
y=title(ax,['EL DATO','DEL CLIENTE'],size=96,step=112)
cards(ax,[('Casi todo pasa por la app de la marca','El cliente deja su medio de pago'),('La rebaja supera a la baja oficial','Por eso el cliente la busca'),('Quién carga, cuándo y cuánto','Lo que después vende tienda y lavado')],y+50)
save(fig,4)
fig,ax=base(5,'LA PREGUNTA DEL OPERADOR')
y=title(ax,['¿QUIÉN PAGA','LA REBAJA?'],size=90,step=108)
cards(ax,[('Las bases no dicen cómo se reparte','Entre cadena, banco y estación'),('Si la pagan banco y marca','La promoción te trae tráfico'),('Si sale de tu margen','Te come la ganancia del mejor día')],y+50)
save(fig,5)
fig,ax=base(6,'QUÉ SIGNIFICA PARA LA ESTACIÓN')
y=title(ax,['LECCIONES','PARA PARAGUAY'],size=90,step=108)
cards(ax,[('Con la pizarra pareja, gana la app','La fidelidad se juega en el celular'),('Antes de sumarte, preguntá quién paga','Como con los G. 500 de Petropar'),('Negociá tu propio acuerdo con un banco','Diferenciarte sin tocar la pizarra')],y+50)
save(fig,6)
fig,ax=base(7,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'Con el calendario completo de descuentos',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center',ha='center')
ax.text(540,990,'Enlace en este posteo',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,7)
print('ok')
