import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/bo01/'; os.makedirs(O,exist_ok=True)
N=6
ID='2027-01-01-precio-gasolina-bolivia-2027-sigue-bs-6-96-subvencion-diesel-baja-16-89-filas-surtidores'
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
fig,ax=base(1,'REGIÓN · BOLIVIA')
for i,(l,c_,z) in enumerate([('BOLIVIA:',W,120),('LA GASOLINA',W,120),('NO SUBE',G,120),('Y EL DIÉSEL BAJA',W,104)]): ax.text(66,[255,385,515,640][i],l,fontfamily=BB,fontsize=z,color=c_,va='center')
ax.add_patch(Rectangle((70,740),140,7,color=G))
for i,l in enumerate(['Pero un rumor de suba llenó de filas','los surtidores en fin de año.']): ax.text(70,830+i*58,l,fontfamily=B,fontweight='bold',fontsize=35,color=W,va='center')
ax.text(70,1060,'Viernes 1 de enero de 2027',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)
for k,(tag,t,items) in enumerate([
 ('LOS PRECIOS',['CUÁNTO CUESTA','CADA LITRO'],[('Gasolina especial: Bs 6,96','Unos USD 0,59, con subvención'),('Diésel: Bs 16,89','Unos USD 1,44, sin subvención'),('El diésel bajó 29 centavos','Antes costaba Bs 17,18'),('Garrafa de gas: Bs 22,50','Congelada hasta diciembre de 2027')]),
 ('LA GASOLINA',['POR QUÉ HUBO','FILAS'],[('Bolivia se comprometió con el FMI','A que los precios cubran los costos en 2027'),('Corrió el rumor de una suba en enero','El Gobierno lo negó'),('Santa Cruz pidió 2,8 millones de litros','Lo habitual es de 2 a 2,3 millones por día'),('Cochabamba: hasta tres horas de espera','En la última semana del año')]),
 ('LO QUE FALTA',['LA FECHA','A MIRAR'],[('12 de enero','Vence el plazo del decreto de la gasolina'),('El Gobierno promete ampliarlo','La norma todavía no estaba publicada'),('USD 200 millones por mes','Cuesta subvencionar, según el ministro'),('El diésel sigue con fórmula','Cambia cada pocos días')]),
 ('TU ESTACIÓN',['QUÉ SIGNIFICA','PARA LA ESTACIÓN'],[('En Bolivia: cuidá el stock','Pedí volumen antes del 12 de enero'),('Diésel: medí antes de cada cambio','El precio nuevo te agarra con stock viejo'),('En el Chaco paraguayo','La presión de frontera es sobre la nafta'),('Paraguay tiene su fecha: 15 de enero','Vence el ISC en 0 % del diésel')])]):
    fig,ax=base(k+2,tag); y=title(ax,t,size=88,step=100); cards(ax,items,y+50); save(fig,k+2)
fig,ax=base(6,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'¿Pasa lo mismo en tu país?',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center',ha='center')
ax.text(540,990,'Link en la bio',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,6); print('ok')
