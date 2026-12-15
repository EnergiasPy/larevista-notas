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
ID='2026-12-15-rio-paraguay-crecida-asuncion-8-metros-estaciones-de-servicio-tanques-flotacion'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
ax.text(80,72,'OPERACIÓN · PARAGUAY',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'RÍO PARAGUAY EN CRECIDA: OJO CON LOS TANQUES',fontfamily=BB,fontsize=58,color=NV,va='center')
ax.text(80,214,'Cuando sube el río, sube la napa: un tanque enterrado con poco producto puede flotar.',fontfamily=B,fontsize=23,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
ax.text(80,292,'ALTURA DEL RÍO PARAGUAY EN ASUNCIÓN (METROS)',fontfamily=B,fontweight='bold',fontsize=20,color=MU,va='center')
base_y=640; sc=34
bars=[('LUN. 14/12',6.82,NV,'6,82'),('NIVEL CRÍTICO',7.0,'#E0A100','7'),('PROYECCIÓN FIN DE DIC.',8.20,RD,'8,20'),('RÉCORD 1983',9.0,'#8A99A8','+9')]
for i,(n,v,c,l) in enumerate(bars):
    x=140+i*350; h=v*sc
    rb(ax,x,base_y-h,200,h,c,8)
    ax.text(x+100,base_y-h-30,l,fontfamily=BB,fontsize=44,color=c,ha='center',va='center')
    ax.text(x+100,base_y+30,n,fontfamily=B,fontweight='bold',fontsize=18,color=NV,ha='center',va='top',linespacing=1.0)
ax.add_patch(Rectangle((100,base_y),1420,2,color='#B8C4D0'))
rb(ax,80,722,1440,110,NV,10)
for i,(k,d1) in enumerate([('6.935 FAMILIAS','desplazadas en Asunción'),('+19 CM','en 24 horas, del 13 al 14/12'),('PASTA','medí agua todos los días')]):
    x=120+i*470
    ax.text(x,760,k,fontfamily=BB,fontsize=38,color='#6DBB78',va='center')
    ax.text(x,802,d1,fontfamily=B,fontweight='semibold',fontsize=18,color='white',va='center')
ax.text(80,866,'No dejes los tanques casi vacíos: con napa alta, el producto es peso que lo mantiene en su lugar.',fontfamily=B,fontweight='semibold',fontsize=20,color=NV,va='center')
ax.add_patch(Rectangle((80,898),1440,1,color='#DCE3EA'))
ax.text(80,928,'Datos: DMH y Municipalidad de Asunción (14/12/2026).',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('rio15-web.png',facecolor='white'); Image.open('rio15-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
