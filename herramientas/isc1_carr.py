import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/isc1/'; os.makedirs(O,exist_ok=True)
N=5
ID='2027-01-01-decreto-7425-prorroga-isc-cero-diesel-gasoil-tipo-iii-hasta-15-enero-2027'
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
fig,ax=base(1,'PARAGUAY · PRIMICIA')
for i,(l,c_,z) in enumerate([('EL DIÉSEL',W,128),('SIGUE SIN ISC',G,128),('HASTA EL',W,112),('15 DE ENERO',W,112)]): ax.text(66,[255,395,530,650][i],l,fontfamily=BB,fontsize=z,color=c_,va='center')
ax.add_patch(Rectangle((70,750),140,7,color=G))
for i,l in enumerate(['El Decreto 7425 prorroga la tasa de 0 %.','El impuesto no vuelve hoy.']): ax.text(70,840+i*62,l,fontfamily=B,fontweight='bold',fontsize=35,color=W,va='center')
ax.text(70,1060,'Viernes 1 de enero de 2027',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)
for k,(tag,t,items) in enumerate([
 ('EL DECRETO',['QUÉ DICE','EL 7425'],[('ISC en 0 % hasta el 15 de enero','Antes vencía el 31 de diciembre'),('Solo para el gasoil tipo III','El diésel común'),('No toca las naftas ni el premium','Siguen con su impuesto de siempre'),('Firmado el 30 de diciembre','Por el presidente Pedro Alliana')]),
 ('LOS NÚMEROS',['CUÁNTO','ESTÁ EN JUEGO'],[('Unos G. 680 por litro','Es lo que pesa el ISC del diésel común'),('18 %: la tasa normal','La que vuelve si no hay otra prórroga'),('G. 8.685 por litro en Petropar','Precio del diésel común al 31 de diciembre'),('G. 8.680 a G. 8.690 en los privados','Al 31 de diciembre')]),
 ('TU ESTACIÓN',['QUÉ HACER','EN LA ESTACIÓN'],[('Hoy no sube el costo por impuesto','Revisá cualquier aviso de suba por el ISC'),('Anotá el viernes 15 de enero','El 16 puede volver el 18 %'),('Hablá antes con tu distribuidora','Por los pedidos del 14 y el 15'),('Lo que sí cambió hoy: la mezcla','El gasoil ya lleva 8 % de biodiésel')])]):
    fig,ax=base(k+2,tag); y=title(ax,t,size=88,step=100); cards(ax,items,y+50); save(fig,k+2)
fig,ax=base(5,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'¿Te avisaron una suba del diésel para hoy?',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center',ha='center')
ax.text(540,990,'Link en la bio',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,5); print('ok')
