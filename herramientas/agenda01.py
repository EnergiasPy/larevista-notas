import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; NV='#0C1A29'; RD='#C0252D'; GR='#3A7D44'; MU='#4A5B6C'; SO='#F0F4F8'
R='/home/claude/larevista-notas/img/'; ID='2026-12-01-habra-rebaja-combustible-alliana-recibe-wilka-petropar'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
ax.text(80,72,'AGENDA OFICIAL · PARAGUAY','',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center') if False else ax.text(80,72,'AGENDA OFICIAL · PARAGUAY',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'LA LÍNEA QUE MIRA EL SECTOR',fontfamily=BB,fontsize=70,color=NV,va='center')
ax.text(80,214,'La agenda del presidente para hoy, publicada por la Presidencia de la República',fontfamily=B,fontsize=23,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))

im=Image.open('/home/claude/out/dic01/ag-top.jpg').convert('RGB')
x0,y0,w=80,300,660; h=int(im.height*w/im.width)
ax.imshow(im,extent=(x0,x0+w,y0+h,y0),zorder=2,aspect='auto')
ax.add_patch(Rectangle((x0,y0),w,h,fill=False,ec='#DCE3EA',lw=2,zorder=3))
ry=y0+h*(498/700); rh=h*(196/700)
ax.add_patch(Rectangle((x0+6,ry),w-12,rh,fill=False,ec=RD,lw=4,zorder=4))

rb=lambda x,y,w_,h_,c,r=10: ax.add_patch(FancyBboxPatch((x,y),w_,h_,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
rb(80,650,660,172,NV)
ax.text(120,698,'LO QUE NO DICE',fontfamily=BB,fontsize=30,color='#6DBB78',va='center')
for i,l in enumerate(['No informa el temario de la reunión.','Hasta ahora, lo único confirmado','sigue siendo la baja del gas.']):
    ax.text(120,742+i*28,l,fontfamily=B,fontweight='semibold',fontsize=19,color='#C9D4DF',va='center')

X=790
rb(X,300,730,230,SO); ax.add_patch(Rectangle((X,300),8,230,color=RD))
ax.text(X+40,350,'LO QUE DICE LA AGENDA',fontfamily=B,fontweight='bold',fontsize=20,color=MU,va='center')
ax.text(X+40,420,'HOY, 11:00',fontfamily=BB,fontsize=72,color=RD,va='center')
ax.text(X+40,480,'William Wilka, presidente de Petropar,',fontfamily=B,fontweight='semibold',fontsize=20,color=NV,va='center')
ax.text(X+40,508,'en Mburuvicha Róga, la residencia presidencial',fontfamily=B,fontweight='semibold',fontsize=20,color=NV,va='center')

rb(X,560,730,262,SO); ax.add_patch(Rectangle((X,560),8,262,color=RD))
ax.text(X+40,610,'POR QUÉ EL SECTOR LA MIRA',fontfamily=B,fontweight='bold',fontsize=20,color=MU,va='center')
ax.text(X+40,682,'-12,9 %',fontfamily=BB,fontsize=72,color=RD,va='center')
ax.text(X+40,744,'cayó la venta de gasoil en octubre contra',fontfamily=B,fontweight='semibold',fontsize=20,color=NV,va='center')
ax.text(X+40,772,'setiembre. El tipo III, el más vendido, 15,1 %.',fontfamily=B,fontweight='semibold',fontsize=20,color=NV,va='center')

ax.text(80,872,'LA DECISIÓN NO ES SOLO DE PRECIO',fontfamily=BB,fontsize=46,color=GR,va='center')
ax.text(782,872,'es de volumen: el que vende diésel perdió litros.',fontfamily=B,fontweight='semibold',fontsize=21,color=NV,va='center')
ax.add_patch(Rectangle((80,900),1440,1,color='#DCE3EA'))
ax.text(80,932,'Fuente: agenda oficial de la Presidencia de la República del 1 de diciembre de 2026.',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('ag-web.png',facecolor='white'); Image.open('ag-web.png').convert('RGB').save(R+ID+'-2.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-2.jpg')/1024),'KB')
