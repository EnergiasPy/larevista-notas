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
ID='2026-12-14-costo-del-apagon-paraguay-entre-24-y-307-millones-aper-calculo'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
ax.text(80,72,'ECONOMÍA · PARAGUAY',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'EL APAGÓN: DOS CÁLCULOS, DOS CIFRAS MUY DISTINTAS',fontfamily=BB,fontsize=58,color=NV,va='center')
ax.text(80,214,'No hay cifra oficial. Las dos estimaciones son privadas y preliminares, y miden cosas distintas.',fontfamily=B,fontsize=23,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
ax.text(80,292,'COSTO ESTIMADO DEL APAGÓN (MILLONES DE USD)',fontfamily=B,fontweight='bold',fontsize=20,color=MU,va='center')
x0=480; sc=3.2
def X(v): return x0+v*sc
for v in (0,100,200,300):
    ax.add_patch(Rectangle((X(v),330),1,300,color='#DCE3EA')); ax.text(X(v),648,str(v),fontfamily=B,fontsize=17,color=MU,ha='center',va='center')
rows=[('ESTA REVISTA','Actividad perdida, sin daños',24,47,NV,'24 a 47'),('APER · MONITOR VBC','Método no publicado',156,307,RD,'156 a 307')]
for i,(n,d,lo,hi,c,lab) in enumerate(rows):
    y=360+i*130
    ax.text(80,y+22,n,fontfamily=B,fontweight='bold',fontsize=22,color=NV,va='center')
    ax.text(80,y+56,d,fontfamily=B,fontsize=18,color=MU,va='center')
    ax.add_patch(Rectangle((X(0),y+30),X(lo)-X(0),16,color='#E6ECF2'))
    rb(ax,X(lo),y+8,X(hi)-X(lo),60,c,8)
    ax.text(X(hi)+14 if hi<200 else (X(lo)+X(hi))/2,y+38,lab,fontfamily=BB,fontsize=40,color=c if hi<200 else 'white',va='center',ha='left' if hi<200 else 'center')
ax.add_patch(Rectangle((X(96)-1.5,330),3,300,color=GR))
ax.text(X(96)+10,342,'96: toda la zona parada 1,3 días',fontfamily=B,fontweight='bold',fontsize=17,color=GR,va='center')
rb(ax,80,682,1440,128,NV,10)
for i,(k,d1) in enumerate([('53 GWh','sin entregar en tres días, según la APER'),('USD 2,9 A 5,8','por kWh, lo que implica la cifra de la APER'),('68.000','clientes sin luz el domingo a las 18')]):
    x=120+i*470
    ax.text(x,730,k,fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
    ax.text(x,776,d1,fontfamily=B,fontweight='semibold',fontsize=18,color='white',va='center')
ax.text(80,856,'Lo que pase de 96 millones tiene que venir de daños, mercadería y costos que no son la actividad del día.',fontfamily=B,fontweight='semibold',fontsize=20,color=NV,va='center')
ax.add_patch(Rectangle((80,888),1440,1,color='#DCE3EA'))
ax.text(80,922,'Datos: APER, ANDE y Banco Central del Paraguay. Comparación y cálculo por kWh de esta revista.',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('ap14-web.png',facecolor='white'); Image.open('ap14-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
