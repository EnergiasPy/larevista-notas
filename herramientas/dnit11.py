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
ID='2026-12-11-dnit-vencimientos-diciembre-2026-prorroga-temporal-lunes-14-estaciones'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
ax.text(80,72,'IMPUESTOS · PARAGUAY',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'DNIT: LOS VENCIMIENTOS PASAN AL LUNES 14',fontfamily=BB,fontsize=66,color=NV,va='center')
ax.text(80,214,'Lo que vencía entre el 7 y el 11 de diciembre se puede cumplir hasta el lunes, sin multas.',fontfamily=B,fontsize=23,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
days=[('LUN',7),('MAR',8),('MIÉ',9),('JUE',10),('VIE',11),('SÁB',12),('DOM',13),('LUN',14)]
w=165; g=17; x0=80
for i,(d,n) in enumerate(days):
    x=x0+i*(w+g)
    col = GR if n==14 else (SO if n in (12,13) else '#FBE9EA')
    tc = 'white' if n==14 else (MU if n in (12,13) else RD)
    rb(ax,x,300,w,230,col,10)
    ax.text(x+w/2,345,d,fontfamily=B,fontweight='bold',fontsize=22,color=tc,va='center',ha='center')
    ax.text(x+w/2,430,str(n),fontfamily=BB,fontsize=92,color=tc,va='center',ha='center')
    lab='NUEVA FECHA' if n==14 else ('' if n in (12,13) else 'VENCÍA')
    ax.text(x+w/2,502,lab,fontfamily=B,fontweight='bold',fontsize=16,color=tc,va='center',ha='center')
ax.text(80,566,'Diciembre de 2026. El temporal fue el martes 8.',fontfamily=B,fontsize=18,color=MU,va='center')
rb(ax,80,606,1440,194,NV,10)
for i,(k,d1,d2) in enumerate([('SIN MULTAS','La DNIT aclaró que el','traslado no las computa'),('2 CAMBIOS','Primero al viernes 11,','después al lunes 14'),('NO MENCIONA','Los plazos de la factura','electrónica: revisalos aparte')]):
    x=120+i*470
    ax.text(x,668,k,fontfamily=BB,fontsize=50,color='#6DBB78',va='center')
    ax.text(x,726,d1,fontfamily=B,fontweight='semibold',fontsize=20,color='white',va='center')
    ax.text(x,756,d2,fontfamily=B,fontweight='semibold',fontsize=20,color='white',va='center')
ax.text(80,856,'Los contadores piden más plazo y que se exoneren multas, recargos e intereses durante la emergencia.',fontfamily=B,fontweight='semibold',fontsize=21,color=NV,va='center')
ax.add_patch(Rectangle((80,888),1440,1,color='#DCE3EA'))
ax.text(80,922,'Datos: Dirección Nacional de Ingresos Tributarios (DNIT) y Colegio de Contadores del Paraguay.',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('dnit11-web.png',facecolor='white'); Image.open('dnit11-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
