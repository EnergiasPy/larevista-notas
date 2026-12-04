import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/uy04/'; os.makedirs(O,exist_ok=True)
N=7
ID='2026-12-04-uruguay-nafta-baja-gasoil-congelado-brecha-ursea'
def rb(ax,x,y,w,h,c,r=14): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
def base(n, kicker):
    fig=plt.figure(figsize=(10.8,13.5),dpi=100,facecolor=BG); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1080); ax.set_ylim(1350,0); ax.axis('off')
    for i,c in enumerate(['#7BAFD4','#FFFFFF','#0038A8']): ax.add_patch(Rectangle((0,i*7),1080,7,color=c))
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

fig,ax=base(1,'REGIÓN · URUGUAY')
for i,(l,c) in enumerate([('URUGUAY BAJÓ',W),('LA NAFTA Y',G),('CONGELÓ EL GASOIL',G)]):
    ax.text(66,250+i*132,l,fontfamily=BB,fontsize=84,color=c,va='center')
ax.add_patch(Rectangle((70,700),140,7,color=G))
for i,l in enumerate(['El mismo martes que Paraguay','bajó el diésel y dejó','quietas las naftas']):
    ax.text(70,790+i*62,l,fontfamily=B,fontweight='bold',fontsize=38,color=W,va='center')
ax.text(70,1060,'Los dos países terminaron sosteniendo el gasoil',fontfamily=B,fontweight='semibold',fontsize=26,color=M,va='center')
save(fig,1)

fig,ax=base(2,'LOS PRECIOS DESDE EL 1 DE DICIEMBRE')
y=title(ax,['LA NAFTA','BAJA 3,8 %'],size=90,step=108)
cards(ax,[('Nafta Súper: $ 87,01 por litro','Se alineó con la referencia de URSEA'),('Gasoil 50S: $ 62,79, sin cambios','Octavo mes de precio sostenido'),('Supergás: $ 93,56 el kilo','Tampoco se movió')],y+50)
save(fig,2)

fig,ax=base(3,'LO QUE NO SE TRASLADÓ')
y=title(ax,['FALTAN','22 %'],size=104,step=118)
cards(ax,[('Aplicar la referencia al gasoil 50S','sería subirlo unos $ 13 por litro'),('Lo dice el propio Ministerio','de Industria, Energía y Minería'),('La contención rige desde abril','Por el conflicto en Medio Oriente')],y+60)
save(fig,3)

fig,ax=base(4,'EL ESPEJO CON PARAGUAY')
y=title(ax,['LA MISMA','PELÍCULA','AL REVÉS'],size=76,step=92)
cards(ax,[('Uruguay bajó la nafta','y dejó el gasoil quieto'),('Paraguay bajó el diésel G. 300','y no tocó ninguna de las tres naftas'),('Los dos sostienen el gasoil','uno con el precio, el otro con el impuesto')],y+40)
save(fig,4)

fig,ax=base(5,'EL TAMAÑO DEL ESCALÓN')
y=title(ax,['22 % CONTRA','7,8 %'],size=82,step=100)
cards(ax,[('En Uruguay, cerrar la brecha','sería un 22 % sobre el surtidor'),('En Paraguay, si vuelve el ISC','son G. 680: cerca de un 7,8 %'),('Uruguay tiene el ajuste más grande','pero sin fecha. Paraguay, el 1 de enero')],y+50)
save(fig,5)

fig,ax=base(6,'QUÉ SIGNIFICA PARA LA ESTACIÓN')
y=title(ax,['PLANIFICÁ','SOBRE EL','PRECIO REAL'],size=70,step=86)
cards(ax,[('Mientras siga la contención','el gasoil es lo más previsible del mostrador'),('Preparale la explicación al cliente','Un salto de dos dígitos sin aviso se lee mal'),('Y en la frontera, mirá las dos pizarras','Ahí se nota antes que en las estadísticas')],y+40)
save(fig,6)

fig,ax=base(7,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'Con la comparación completa entre Uruguay y Paraguay',fontfamily=B,fontweight='semibold',fontsize=25,color=M,va='center',ha='center')
ax.text(540,990,'Enlace en este posteo',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,7)
print('ok')
