# Placa web 1600x1067 · Paraguay · Dos compras de stock en diciembre · 03/12/2026
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; NV='#0C1A29'; RD='#C0252D'; GR='#3A7D44'; MU='#4A5B6C'; SO='#F0F4F8'
def rb(ax,x,y,w,h,c,r=10): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
ID='2026-12-07-que-hay-debajo-de-una-estacion-de-servicio'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
ax.text(80,72,'TÉCNICA Y MANTENIMIENTO · INTERACTIVO',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,140,'QUÉ HAY DEBAJO DE UNA ESTACIÓN',fontfamily=BB,fontsize=70,color=NV,va='center')
ax.text(80,200,'Ocho capas que el cliente nunca ve. Recorrelas en el esquema interactivo.',fontfamily=B,fontsize=23,color=MU,va='center')
im=plt.imread('/tmp/claude-0/-home-claude/ba48a484-4b4b-549d-9611-4438eea46fb5/scratchpad/corte.png')
ax.imshow(im,extent=(80,1000,915,240),zorder=2)
labs=['Tanques de doble pared','Fosa y anclaje','Cañerías y cámaras','Detección de pérdidas','Descarga y venteos','Losa y pavimento','Separador','Eléctrica antiexplosiva']
for i,l in enumerate(labs):
    y=268+i*80
    ax.add_patch(plt.Circle((1065,y),24,color=NV)); ax.text(1065,y+2,str(i+1),fontfamily=BB,fontsize=30,color='white',ha='center',va='center')
    ax.text(1108,y,l,fontfamily=B,fontweight='semibold',fontsize=24,color=NV,va='center')
ax.text(1040,935,'Tocá cada capa en energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=21,color=GR,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('deb07-web.png',facecolor='white'); Image.open('deb07-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
