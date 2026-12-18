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
ID='2026-12-18-tormenta-hoy-dmh-150-mm-100-kmh-granizo-como-operar-estacion-de-servicio-durante-temporal'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
ax.text(80,72,'OPERACIÓN Y SEGURIDAD · PARAGUAY',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'TORMENTA HOY: LA DMH SUBE EL AVISO',fontfamily=BB,fontsize=62,color=NV,va='center')
ax.text(80,214,'Boletín actualizado del 17/12. Entra esta noche por el sur y el sábado de madrugada llega a Central y Asunción.',fontfamily=B,fontsize=22,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
def blk(x,k,big,d1,d2,col):
    rb(ax,x,290,453,290,SO,10); ax.add_patch(Rectangle((x,290),8,290,color=col))
    ax.text(x+40,340,k,fontfamily=B,fontweight='bold',fontsize=21,color=MU,va='center')
    ax.text(x+40,436,big,fontfamily=BB,fontsize=66,color=NV,va='center')
    ax.text(x+40,522,d1,fontfamily=B,fontweight='semibold',fontsize=21,color=NV,va='center')
    ax.text(x+40,552,d2,fontfamily=B,fontweight='semibold',fontsize=21,color=MU,va='center')
blk(80,'LLUVIA','40-150 mm','80 a 150 en centro, sur y este','El miércoles eran 50 a 100',RD)
blk(573,'VIENTO','100 km/h','Ráfagas, con picos mayores','Chapas, marquesinas y carteles',RD)
blk(1066,'GRANIZO','Ocasional','Y alta frecuencia de rayos','Sin descarga de cisternas',RD)
rb(ax,80,616,1440,184,NV,10)
for i,(k,d1,d2) in enumerate([('VIERNES NOCHE','Ñeembucú, Misiones, Itapúa,','Caazapá y Paraguarí'),('SÁBADO MADRUGADA','Central, Asunción, Cordillera,','Caaguazú, Alto Paraná y el norte'),('CON RAYOS','no se descarga ni se abren','bocas de tanque: se espera')]):
    x=120+i*470
    ax.text(x,674,k,fontfamily=BB,fontsize=44,color='#6DBB78',va='center')
    ax.text(x,730,d1,fontfamily=B,fontweight='semibold',fontsize=20,color='white',va='center')
    ax.text(x,760,d2,fontfamily=B,fontweight='semibold',fontsize=20,color='white',va='center')
ax.text(80,856,'Apenas pase: medir agua en los tanques antes de volver a vender y revisar tapas, sumps y marquesina.',fontfamily=B,fontweight='semibold',fontsize=21,color=NV,va='center')
ax.add_patch(Rectangle((80,888),1440,1,color='#DCE3EA'))
ax.text(80,922,'Datos: Dirección de Meteorología e Hidrología, boletín especial de tormentas del 17/12/2026, vigente viernes 18 y sábado 19.',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('tm18-web.png',facecolor='white'); Image.open('tm18-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
