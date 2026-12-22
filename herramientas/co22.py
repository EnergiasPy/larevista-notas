# Placa web 1600x1067 · Argentina · Ley bonaerense de aviso de precios · 19/12/2026
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; NV='#0C1A29'; RD='#C0252D'; GR='#3A7D44'; MU='#4A5B6C'; SO='#F0F4F8'
def rb(ax,x,y,w,h,c,r=10): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
ID='2026-12-22-costanera-asuncion-cota-64-rio-paraguay-pronostico-9-95-record-1983'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
ax.text(80,72,'COMBUSTIBLES Y EESS · PARAGUAY',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'COSTANERA: EL RÍO, AL RAS DEL BORDE',fontfamily=BB,fontsize=60,color=NV,va='center')
ax.text(80,214,'La Costanera está a cota 64, unos 9,90 m en la escala del puerto. El pronóstico, 9,95 m.',fontfamily=B,fontsize=22,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
def blk(x,k,big,u,d1,d2):
    rb(ax,x,290,700,290,SO,10); ax.add_patch(Rectangle((x,290),8,290,color=RD))
    ax.text(x+44,340,k,fontfamily=B,fontweight='bold',fontsize=22,color=MU,va='center')
    ax.text(x+44,436,big,fontfamily=BB,fontsize=110,color=NV,va='center')
    ax.text(x+44+len(big)*50+20,452,u,fontfamily=B,fontweight='bold',fontsize=40,color=NV,va='center')
    ax.text(x+44,522,d1,fontfamily=B,fontweight='semibold',fontsize=22,color=NV,va='center')
    ax.text(x+44,552,d2,fontfamily=B,fontweight='semibold',fontsize=22,color=MU,va='center')
blk(80,'BORDE DE LA COSTANERA','9,90','m','Cota 64 sobre el nivel del mar','Récord 1983: 9,01 m')
blk(820,'PRONÓSTICO OFICIAL, 28/12','9,95','m','Rango: de 9,57 a 10,83 m','Hoy (21/12): 8,50 m')
rb(ax,80,616,1440,184,NV,10)
for i,(k,d1,d2) in enumerate([('CONCEPCIÓN','9,30 m el 21/12;','pronóstico 9,79 m'),('ALBERDI','9,10 m el 21/12;','pronóstico 10,53 m'),('HASTA MAYO','damnificados como mínimo,','según la DMH')]):
    x=120+i*470
    ax.text(x,674,k,fontfamily=BB,fontsize=50,color='#6DBB78',va='center')
    ax.text(x,730,d1,fontfamily=B,fontweight='semibold',fontsize=20,color='white',va='center')
    ax.text(x,760,d2,fontfamily=B,fontweight='semibold',fontsize=20,color='white',va='center')
ax.text(80,856,'Cerca del río: compará la cota de tu terreno con el récord y el pronóstico de tu ciudad.',fontfamily=B,fontweight='semibold',fontsize=21,color=NV,va='center')
ax.add_patch(Rectangle((80,888),1440,1,color='#DCE3EA'))
ax.text(80,922,'Datos: DMH, pronóstico hidrológico del 21/12/2026; proyectos de la Costanera Norte y Sur (cota 64 msnm).',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('co22-web.png',facecolor='white'); Image.open('co22-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
