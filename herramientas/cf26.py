# Placa web · CAF presta USD 263 millones a la ANDE · 26/12/2026
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; NV='#0C1A29'; RD='#C0252D'; GR='#3A7D44'; MU='#4A5B6C'; SO='#F0F4F8'
def rb(ax,x,y,w,h,c,r=10): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
ID='2026-12-26-caf-prestamo-263-millones-ande-linea-500-kv-emboscada-horqueta-norte-chaco'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
NB='\u00a0'
ax.text(80,72,'ELECTRICIDAD · ANUNCIO DE CAF DEL 21 DE DICIEMBRE DE 2026',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'USD 263 MILLONES PARA LLEVAR 500 KV AL NORTE',fontfamily=BB,fontsize=68,color=NV,va='center')
ax.text(80,214,'CAF financia la línea Emboscada–Horqueta de la ANDE. No se informaron plazos de obra.',fontfamily=B,fontsize=22,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
C=[('USD 263 MILLONES','presta CAF: el 82 % del costo'),('USD 319 MILLONES','cuesta la obra completa'),('260 KM','de línea de 500 kV'),('2.000 MVA','de capacidad de transporte'),('7 DEPARTAMENTOS','del centro, el norte y el Chaco'),('1,16 MILLONES','de habitantes alcanzados')]
for k,(big,t) in enumerate(C):
    x=80+(k%2)*730; y=290+(k//2)*190
    rb(ax,x,y,710,165,SO,12); ax.add_patch(Rectangle((x,y),8,165,color=RD if k==0 else GR))
    ax.text(x+40,y+62,big,fontfamily=BB,fontsize=62,color=RD if k==0 else NV,va='center')
    ax.text(x+42,y+125,t,fontfamily=B,fontsize=24,color=MU,va='center')
ax.add_patch(Rectangle((80,884),1440,1,color='#DCE3EA'))
ax.text(80,922,'Concepción, Amambay, San Pedro, Canindeyú, Cordillera, Presidente Hayes y Boquerón. Datos: CAF y ANDE.',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('cf26-web.png',facecolor='white'); Image.open('cf26-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
