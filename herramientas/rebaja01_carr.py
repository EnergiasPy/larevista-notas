import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/rebaja01/'; os.makedirs(O,exist_ok=True)
N=7
ID='2026-12-01-habra-rebaja-combustible-alliana-recibe-wilka-petropar'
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
for i,(l,c) in enumerate([('¿AL FINAL',W),('HABRÁ REBAJA?',G)]):
    ax.text(66,300+i*150,l,fontfamily=BB,fontsize=104,color=c,va='center')
ax.add_patch(Rectangle((70,660),140,7,color=G))
for i,l in enumerate(['La agenda oficial pone hoy,','a las 11:00, al titular de Petropar','en Mburuvicha Róga']):
    ax.text(70,760+i*62,l,fontfamily=B,fontweight='bold',fontsize=40,color=W,va='center')
ax.text(70,1060,'La agenda no informa el temario:',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
ax.text(70,1100,'una audiencia no es un anuncio de precios',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)

fig,ax=base(2,'LA LÍNEA QUE MIRA EL SECTOR')
y=title(ax,['HOY,','11:00'],size=104,step=118)
cards(ax,[('William Wilka, presidente de Petropar','Figura en la agenda oficial de la Presidencia'),('En Mburuvicha Róga','La residencia presidencial, no el Palacio de López'),('Sin temario publicado','La agenda dice la hora, el nombre y el lugar')],y+60)
save(fig,2)

fig,ax=base(3,'EL HILO DE CUATRO DÍAS')
y=title(ax,['VIERNES, LUNES,','HOY MARTES'],size=76,step=92)
cards(ax,[('Viernes: bajó el gas','G. 600 por kilo, y Alliana dijo que "no va a ser la última"'),('Lunes: Wilka no confirmó nada','Revisan las últimas importaciones y el costo de reponer'),('Hoy es el segundo de los dos días','Que el propio Gobierno había mencionado el viernes')],y+60)
save(fig,3)

fig,ax=base(4,'POR QUÉ PESA MÁS QUE LAS ANTERIORES')
y=title(ax,['LA VENTA DE GASOIL','CAYÓ 12,9 %'],size=70,step=86)
cards(ax,[('15,1 % cayó el gasoil tipo III','El más vendido del país, octubre contra setiembre'),('Las ocho primeras marcas bajaron','Sin excepción: no es que uno le ganó mercado a otro'),('Las naftas subieron 1 %','Se achicó el gasoil, y nada más que el gasoil')],y+60)
save(fig,4)

fig,ax=base(5,'DÓNDE ESTÁ LA LLAVE')
y=title(ax,['NO ES PETROPAR:','ES EL ISC'],size=82,step=98)
cards(ax,[('Las naftas ya usaron su margen','Lo dijo Wilka: la reducción de naftas ya ocurrió'),('El diésel necesita recorte impositivo','Un ajuste del gasoil requiere bajar el ISC'),('El ISC al 50 % vence el 31','Es una decisión fiscal, no de la estatal')],y+60)
save(fig,5)

fig,ax=base(6,'QUÉ HACER HOY EN TU ESTACIÓN')
y=title(ax,['TRES COSAS,','ANTES DEL MEDIODÍA'],size=62,step=76)
cards(ax,[('No hagas compras grandes hasta saber','Cargar caro hoy te come el margen de toda esa carga'),('Llamá a tu distribuidora','Preguntá qué haría su precio si Petropar mueve'),('Si no hay anuncio, tampoco es neutro','La decisión del diésel se corre contra el 31')],y+50)
save(fig,6)

fig,ax=base(7,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'La actualizamos con lo que salga de las 11:00',fontfamily=B,fontweight='semibold',fontsize=30,color=M,va='center',ha='center')
ax.text(540,990,'Enlace en este posteo',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,7)
print('ok')
