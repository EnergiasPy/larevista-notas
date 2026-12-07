import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/br07/'; os.makedirs(O,exist_ok=True)
N=7
ID='2026-12-07-brasil-subsidio-diesel-vence-diciembre-estaciones-frontera'
def rb(ax,x,y,w,h,c,r=14): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
def base(n, kicker):
    fig=plt.figure(figsize=(10.8,13.5),dpi=100,facecolor=BG); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1080); ax.set_ylim(1350,0); ax.axis('off')
    for i,c in enumerate(['#009C3B','#FFDF00','#002776']): ax.add_patch(Rectangle((0,i*7),1080,7,color=c))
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




fig,ax=base(1,'REGIÓN · BRASIL')
for i,(l,c_) in enumerate([('BRASIL:',W),('EL SUBSIDIO AL',W),('DIÉSEL VENCE',G)]):
    ax.text(66,250+i*132,l,fontfamily=BB,fontsize=96,color=c_,va='center')
ax.add_patch(Rectangle((70,700),140,7,color=G))
for i,l in enumerate(['Y cae la misma semana','que el ISC en cero','del gasoil en Paraguay']):
    ax.text(70,790+i*62,l,fontfamily=B,fontweight='bold',fontsize=38,color=W,va='center')
ax.text(70,1060,'Qué cambia para las estaciones de frontera',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)
for k,(tag,t,items) in enumerate([
 ('LO QUE VENCE',['R$ 2,12','POR LITRO'],[('Subvención al diésel comercializado','Prorrogada 30 días desde el 27/11'),('Cuesta R$ 8.000 a 10.500 millones','Según Planificación de Brasil'),('El apoyo de R$ 1,40 al importado','No se renovó el 13/11')]),
 ('EL PRECIO',['R$ 7,29','EN BOMBA'],[('Diésel S10, precio medio','Mediados de noviembre, según la ANP'),('La subvención es 3 de cada 10 reales','Cálculo de esta revista'),('Cuánto sube si se corta, no se sabe','Depende de quién lo traslade')]),
 ('Y EN PARAGUAY',['LA MISMA','SEMANA'],[('El 31 vence el ISC en cero','Decreto N° 7298'),('El 1 de enero vuelven unos G. 680','Por litro de gasoil tipo III'),('Dos alivios, dos fechas juntas','Uno de cada lado del río')]),
 ('ENERO EN LA FRONTERA',['TRES','ESCENARIOS'],[('Caen los dos: suben ambas pizarras','La brecha queda parecida'),('Cae solo Paraguay','Parte de la demanda cruza a Brasil'),('Cae solo Brasil','El que tenga stock en Paraguay vende')]),
 ('QUÉ SIGNIFICA PARA LA ESTACIÓN',['QUÉ','HACER'],[('Anotá las dos fechas juntas','31/12 acá, fin de mes allá'),('Stock del 31: no mires solo el ISC','Mirá también la pizarra de enfrente'),('Cerrá precio con flotas antes de Navidad','Te protege del vaivén de enero')])]):
    fig,ax=base(k+2,tag)
    y=title(ax,t,size=96,step=112)
    cards(ax,items,y+50)
    save(fig,k+2)
fig,ax=base(7,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'Con los escenarios de enero en la frontera',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center',ha='center')
ax.text(540,990,'Enlace en este posteo',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,7)
print('ok')
