import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/ar29/'; os.makedirs(O,exist_ok=True)
N=7
ID='2026-11-29-ypf-black-gualeguaychu-corredor-uruguay-estacion'
def rb(ax,x,y,w,h,c,r=14): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
def base(n, kicker):
    fig=plt.figure(figsize=(10.8,13.5),dpi=100,facecolor=BG); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1080); ax.set_ylim(1350,0); ax.axis('off')
    for i,c in enumerate(['#75AADB','#FFFFFF','#75AADB']): ax.add_patch(Rectangle((0,i*7),1080,7,color=c))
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

fig,ax=base(1,'LA ESTACIÓN DEL FUTURO · ARGENTINA')
for i,(l,c) in enumerate([('QUÉ ES',W),('UNA YPF',W),('BLACK',G)]):
    ax.text(66,300+i*142,l,fontfamily=BB,fontsize=104,color=c,va='center')
ax.add_patch(Rectangle((70,700),140,7,color=G))
for i,l in enumerate(['Abrió una en Gualeguaychú,','sobre el corredor al puente','que cruza a Uruguay']):
    ax.text(70,775+i*62,l,fontfamily=B,fontweight='bold',fontsize=40,color=W,va='center')
ax.text(70,1030,'La hizo un operador, no la petrolera',fontfamily=B,fontweight='semibold',fontsize=30,color=G,va='center')
ax.text(70,1130,'Qué puede copiar una estación de ruta',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)

fig,ax=base(2,'EL DATO QUE IMPORTA')
y=title(ax,['LA HIZO','UN OPERADOR'],size=80,step=90)
big3(ax,y,[('7','estaciones Black hay en la Argentina'),('5','las opera Opesa, la operadora de YPF'),('2ª','del formato hecha por un privado')],fs=72,col=[W,M,G])
save(fig,2)

fig,ax=base(3,'QUÉ SE LE SUMÓ')
y=title(ax,['LO QUE','CAMBIÓ'])
cards(ax,[('Atención en cada isla','Un equipo técnico asignado, no solo el despacho'),('YPF Pit Stop','Chequeos rápidos del vehículo antes de seguir'),('Gastronomía','Café de especialidad, horneados y hamburguesas')],y+60)
save(fig,3)

fig,ax=base(4,'LA ESTACIÓN')
y=title(ax,['NO ERA','NUEVA'],size=84,step=92)
cards(ax,[('Ya operaba','Se reconvirtió: el surtidor estaba, lo demás no'),('CM Combustibles SRL','La firma que puso la inversión, de monto no informado'),('41 personas','Trabajan ahí, según el gobierno de Entre Ríos')],y+60)
save(fig,4)

fig,ax=base(5,'EL ANTECEDENTE')
y=title(ax,['UN PREMIO','DE NOVIEMBRE'],size=76,step=88)
cards(ax,[('Nordelta ganó','El certamen internacional de tiendas con gastronomía'),('Diez países','Quedaron atrás en la competencia'),('Otro contexto','Nordelta es un barrio cerrado; esta es una ruta')],y+60)
save(fig,5)

fig,ax=base(6,'QUÉ SIGNIFICA PARA LA ESTACIÓN')
y=title(ax,['MEDÍ ANTES','DE INVERTIR'],size=78,step=88)
cards(ax,[('De cada 100 cargas','Cuántas terminan en una compra en la tienda'),('El margen real','Lo que queda después del personal y la merma'),('Mirá tu corredor','No es lo mismo una ruta de frontera que una avenida')],y+60)
save(fig,6)

fig,ax=base(7,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'Seguinos para la noticia del sector',fontfamily=B,fontweight='semibold',fontsize=34,color=M,va='center',ha='center')
ax.text(540,870,'todos los días',fontfamily=B,fontweight='semibold',fontsize=34,color=M,va='center',ha='center')
ax.text(540,990,'Link en la bio',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,7)
print('ok')
