import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/sr25/'; os.makedirs(O,exist_ok=True)
N=7
ID='2026-12-25-rio-paraguay-supera-record-historico-1983-9-02-metros-asuncion-bajante-2024-combustible'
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
fig,ax=base(1,'CRECIDA DEL RÍO PARAGUAY')
for i,(l,c_,z) in enumerate([('9,02 METROS',G,164),('EL RÍO SUPERÓ',W,112),('EL RÉCORD DE 1983',W,112)]): ax.text(66,[285,480,622][i],l,fontfamily=BB,fontsize=z,color=c_,va='center')
ax.add_patch(Rectangle((70,740),140,7,color=G))
for i,l in enumerate(['Hace menos de 26 meses marcaba','su mínimo histórico']): ax.text(70,830+i*62,l,fontfamily=B,fontweight='bold',fontsize=38,color=W,va='center')
ax.text(70,1060,'Asunción, 24 de diciembre, 21:00',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)
for k,(tag,t,items) in enumerate([
 ('EL RÉCORD',['UN CENTÍMETRO','SOBRE 1983'],[('Jueves, 17:00: 9,01 metros','Igualó la marca de 1983'),('Jueves, 21:00: 9,02 metros','Nuevo récord en Asunción'),('Pico: 9,50 a 9,70 metros','Del 26 de diciembre al 5 de enero')]),
 ('LA HISTORIA',['LAS GRANDES','CRECIDAS'],[('2026: 9,02 metros','La mayor altura medida'),('1983: 9,01 metros','El récord durante 43 años'),('1905: 8,80 metros','El récord hasta 1983'),('1992: 8,55 metros','La mayor entre 1983 y hoy')]),
 ('DE UN EXTREMO AL OTRO',['10,63 METROS','EN 26 MESES'],[('Noviembre de 2024: 1,61 metros bajo cero','Mínimo histórico. Barcazas a media carga o menos'),('Diciembre de 2026: 9,02 metros','Muelles tapados por el agua'),('El río falló dos veces','Primero por falta de agua, ahora por exceso')]),
 ('EL COMBUSTIBLE',['POR QUÉ','TE IMPORTA'],[('Buena parte entra por el río','A terminales de la ribera'),('Con poca agua, flete más caro','Más de 30 % de sobrecosto en 2024'),('Con mucha, puertos cerrados','7 terminales privadas sin operar'),('No se anunciaron cortes ni cupos','Hasta esta mañana')]),
 ('PARA TU ESTACIÓN',['QUÉ HACER','HOY'],[('Medí los tanques','Y confirmá la próxima entrega'),('1983 ya no sirve de referencia','Mirá el nivel real del agua en tu zona'),('Si entra agua, no despaches','Cortá la energía desde un lugar seco'),('Anotá tus días de stock','Con los tanques llenos, por producto')])]):
    fig,ax=base(k+2,tag); y=title(ax,t,size=92,step=108); cards(ax,items,y+50); save(fig,k+2)
fig,ax=base(7,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'¿Hasta dónde llegó el agua en tu zona?',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center',ha='center')
ax.text(540,990,'Link en la bio',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,7); print('ok')
