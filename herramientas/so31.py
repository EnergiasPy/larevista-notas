# Placa web · ANDE licita planta solar de 140 MW · 31/12/2026
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; NV='#0C1A29'; RD='#C0252D'; GR='#3A7D44'; MU='#4A5B6C'; SO='#F0F4F8'
def rb(ax,x,y,w,h,c,r=10): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
ID='2026-12-31-ande-licita-primera-planta-solar-140-mw-loma-plata-chaco-53-dolares-mwh-ley-7599'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
NB='\u00a0'
ax.text(80,72,'PARAGUAY · ENERGÍA SOLAR · 31 DE DICIEMBRE DE 2026',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'LA PRIMERA GRAN PLANTA SOLAR',fontfamily=BB,fontsize=72,color=NV,va='center')
ax.text(80,214,'La ANDE licita la compra de su energía. La construye y la opera un privado, en Loma Plata.',fontfamily=B,fontsize=22,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
D=[('LA POTENCIA','140 MW','De energía solar en Loma Plata,','en el Chaco paraguayo','BOQUERÓN, CHACO',NV),('EL PRECIO TOPE','USD 53','Por megavatio hora.','Gana la tarifa más baja','PRECIO DE REFERENCIA',GR),('EL CONTRATO','28 AÑOS','2 de construcción','y 26 de operación','OFERTAS: 10 DE FEBRERO',NV)]
for k,(p,big,t1,t2,et,c) in enumerate(D):
    x=80+k*487; y=290
    rb(ax,x,y,466,540,SO,12); ax.add_patch(Rectangle((x,y),466,10,color=c))
    ax.text(x+36,y+80,p,fontfamily=BB,fontsize=54,color=NV,va='center')
    ax.text(x+36,y+210,big,fontfamily=BB,fontsize=58,color=c,va='center')
    ax.text(x+38,y+310,t1,fontfamily=B,fontweight='semibold',fontsize=21,color=NV,va='center')
    ax.text(x+38,y+352,t2,fontfamily=B,fontsize=21,color=MU,va='center')
    ax.text(x+36,y+470,et,fontfamily=BB,fontsize=36,color=MU,va='center')
ax.add_patch(Rectangle((80,884),1440,1,color='#DCE3EA'))
ax.text(80,922,'Datos: ANDE, Dirección Nacional de Contrataciones Públicas y Viceministerio de Minas y Energía. Licitación LP2095-26.',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('so31-web.png',facecolor='white'); Image.open('so31-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
