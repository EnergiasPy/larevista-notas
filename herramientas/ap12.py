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
ID='2026-12-12-cuanto-costo-el-apagon-temporal-paraguay-asuncion-central-estimacion'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
ax.text(80,72,'ECONOMÍA · PARAGUAY',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'EL APAGÓN: ENTRE USD 24 Y 47 MILLONES EN PÉRDIDAS',fontfamily=BB,fontsize=58,color=NV,va='center')
ax.text(80,214,'Estimación de esta revista: actividad perdida en Asunción y Central, sin contar daños.',fontfamily=B,fontsize=23,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
ax.text(80,292,'CLIENTES DE LA ANDE SIN LUZ EN ASUNCIÓN Y CENTRAL (MILES)',fontfamily=B,fontweight='bold',fontsize=20,color=MU,va='center')
pts=[('MAR. 8','noche',550),('JUE. 10','mañana',290),('JUE. 10','noche',138),('VIE. 11','noche',110),('SÁB. 12','previsto',55)]
base=610; w=230; g=72; sc=0.4
for i,(d,h,v) in enumerate(pts):
    x=110+i*(w+g); hh=v*sc
    rb(ax,x,base-hh,w,hh,RD if i==0 else (GR if i==4 else NV),8)
    ax.text(x+w/2,base-hh-30,str(v),fontfamily=BB,fontsize=46,color=NV,va='center',ha='center')
    ax.text(x+w/2,base+28,d,fontfamily=B,fontweight='bold',fontsize=19,color=NV,va='center',ha='center')
    ax.text(x+w/2,base+54,h,fontfamily=B,fontsize=17,color=MU,va='center',ha='center')
ax.add_patch(Rectangle((80,base),1440,2,color='#DCE3EA'))
rb(ax,80,682,1440,128,NV,10)
for i,(k,d1) in enumerate([('USD 73 MILLONES','produce por día el área metropolitana'),('1,3 DÍAS','de toda la zona a oscuras, en equivalente'),('25 A 50 %','de actividad perdida en las zonas sin luz')]):
    x=120+i*470
    ax.text(x,730,k,fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
    ax.text(x,776,d1,fontfamily=B,fontweight='semibold',fontsize=18,color='white',va='center')
ax.text(80,856,'Esta semana no había generadores para alquilar: solo para la venta, y con los instaladores saturados.',fontfamily=B,fontweight='semibold',fontsize=20,color=NV,va='center')
ax.add_patch(Rectangle((80,888),1440,1,color='#DCE3EA'))
ax.text(80,922,'Datos: ANDE y Banco Central del Paraguay (cuentas regionales 2024, PIB 2025). Cálculo de esta revista.',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('ap12-web.png',facecolor='white'); Image.open('ap12-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
