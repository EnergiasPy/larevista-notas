import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/e85/'; os.makedirs(O,exist_ok=True)
N=6
ID='2026-12-30-mic-cambia-especificacion-e85-etanol-51-83-por-ciento-resolucion-1017-flex-fuel-estaciones'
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
fig,ax=base(1,'PRIMICIA · PARAGUAY')
for i,(l,c_,z) in enumerate([('EL MIC CAMBIA',W,112),('LA FÓRMULA',W,112),('DEL E-85',G,128)]): ax.text(66,[270,395,535][i],l,fontfamily=BB,fontsize=z,color=c_,va='center')
ax.add_patch(Rectangle((70,640),140,7,color=G))
for i,l in enumerate(['El combustible para autos flex','puede llevar entre 51 % y 83 % de etanol.','Antes: 83 % a 87 %.']): ax.text(70,730+i*60,l,fontfamily=B,fontweight='bold',fontsize=35,color=W,va='center')
ax.text(70,1060,'Resolución MIC N.º 1017 · 29 de diciembre de 2026',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)
for k,(tag,t,items) in enumerate([
 ('LA MEZCLA',['MENOS ETANOL,','MÁS NAFTA'],[('Etanol: de 51 % a 83 %','Antes: de 83 % a 87 %'),('Nafta sin plomo: de 17 % a 49 %','Antes: de 13 % a 17 %'),('El color no cambia','El E-85 sigue siendo naranja'),('Rige desde el 29 de diciembre','Entró en vigor con la firma')]),
 ('LA TABLA',['QUÉ MÁS','CAMBIA'],[('Azufre: el máximo baja a 80 ppm','Antes: 100 ppm'),('Agua: el máximo sube a 0,5 %','Antes: 0,4 %'),('Presión de vapor: 38 a 103 kPa','Antes: 28 a 79 kPa'),('Controles nuevos','Metanol, acidez del etanol y cloruros')]),
 ('EN LA PRÁCTICA',['QUÉ','SIGNIFICA'],[('Más margen para formular','Según el precio del etanol y de la nafta'),('Dos E-85 pueden ser muy distintos','Los dos cumplen, pero no rinden igual'),('Sigue la norma ASTM D5798','Es el motivo que da el MIC'),('No es obligatorio venderlo','Cada estación decide')]),
 ('TU ESTACIÓN',['SI VENDÉS','E-85'],[('Pedí el % de etanol de cada partida','En el certificado de calidad'),('Cuidá el agua en el tanque','El máximo es 0,5 % y el etanol la absorbe'),('Tanque y surtidor exclusivos','Con materiales aptos para alcohol'),('Identificá bien el producto','Es solo para vehículos flex')])]):
    fig,ax=base(k+2,tag); y=title(ax,t,size=88,step=104); cards(ax,items,y+50); save(fig,k+2)
fig,ax=base(6,'')
ax.text(540,410,'LA NOTA COMPLETA',fontfamily=BB,fontsize=100,color=W,va='center',ha='center')
ax.text(540,520,'SALE MAÑANA EN',fontfamily=BB,fontsize=100,color=W,va='center',ha='center')
ax.text(540,640,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,710),220,6,color=G))
ax.text(540,800,'¿Tu estación vende o vendería E-85?',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center',ha='center')
ax.text(540,990,'Seguinos para leerla primero',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,6); print('ok')
