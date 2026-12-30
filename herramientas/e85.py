# Placa web · el MIC cambia la especificación del E-85 (Res. 1017) · 30/12/2026
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; NV='#0C1A29'; RD='#C0252D'; GR='#3A7D44'; MU='#4A5B6C'; SO='#F0F4F8'
def rb(ax,x,y,w,h,c,r=10): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
ID='2026-12-30-mic-cambia-especificacion-e85-etanol-51-83-por-ciento-resolucion-1017-flex-fuel-estaciones'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
NB='\u00a0'
ax.text(80,72,'REGULACIÓN · PARAGUAY · RESOLUCIÓN MIC N.º 1017 DEL 29 DE DICIEMBRE DE 2026',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'EL MIC CAMBIA LA FÓRMULA DEL E-85',fontfamily=BB,fontsize=72,color=NV,va='center')
ax.text(80,214,'El combustible para autos flex puede llevar menos etanol y más nafta.',fontfamily=B,fontsize=22,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
D=[('ETANOL','51 % A 83 %','Etanol anhidro en la mezcla','Antes: 83 % a 87 %','CAMBIA',RD),('NAFTA','17 % A 49 %','Nafta sin plomo en la mezcla','Antes: 13 % a 17 %','CAMBIA',RD),('LA VENTA','NO ES OBLIGATORIA','La estación decide si lo vende','Es solo para vehículos flex','SIGUE IGUAL',GR)]
for k,(p,big,t1,t2,et,c) in enumerate(D):
    x=80+k*487; y=290
    rb(ax,x,y,466,540,SO,12); ax.add_patch(Rectangle((x,y),466,10,color=c))
    ax.text(x+36,y+80,p,fontfamily=BB,fontsize=54,color=NV,va='center')
    ax.text(x+36,y+210,big,fontfamily=BB,fontsize=50 if k==2 else 58,color=c if c==RD else NV,va='center')
    ax.text(x+38,y+310,t1,fontfamily=B,fontweight='semibold',fontsize=21,color=NV,va='center')
    ax.text(x+38,y+352,t2,fontfamily=B,fontsize=21,color=MU,va='center')
    ax.text(x+36,y+470,et,fontfamily=BB,fontsize=40,color=c,va='center')
ax.add_patch(Rectangle((80,884),1440,1,color='#DCE3EA'))
ax.text(80,922,'Datos: Resolución N.º 1017/2026 del Ministerio de Industria y Comercio y Decreto N.º 3241/2025.',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('e85-web.png',facecolor='white'); Image.open('e85-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
