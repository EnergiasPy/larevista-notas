# Placa web · termina la rebaja de Petropar y vence el ISC del diésel · 27/12/2026
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; NV='#0C1A29'; RD='#C0252D'; GR='#3A7D44'; MU='#4A5B6C'; SO='#F0F4F8'
def rb(ax,x,y,w,h,c,r=10): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
ID='2026-12-27-termina-rebaja-petropar-500-vence-isc-diesel-31-diciembre-precios-semana'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
NB='\u00a0'
ax.text(80,72,'PRECIOS · SEMANA DEL 27 DE DICIEMBRE AL 1 DE ENERO',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'LA SEMANA DEL SURTIDOR, DÍA POR DÍA',fontfamily=BB,fontsize=72,color=NV,va='center')
ax.text(80,214,'Termina la rebaja de Petropar y vence el impuesto en cero del diésel. No hay prórrogas anunciadas.',fontfamily=B,fontsize=22,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
D=[('DOMINGO 27','Último día de la rebaja de G. 500 en Petropar',GR),('LUNES 28','Las 188 estaciones adheridas vuelven al precio anterior',RD),('JUEVES 31','Vence el ISC en 0 % para el diésel común',RD),('VIERNES 1','Sin prórroga, el diésel suma unos G. 680 de impuesto por litro',NV)]
for k,(d,t,c) in enumerate(D):
    y=285+k*146
    rb(ax,80,y,1440,126,SO,12); ax.add_patch(Rectangle((80,y),8,126,color=c))
    ax.text(120,y+63,d,fontfamily=BB,fontsize=54,color=c,va='center')
    ax.text(470,y+63,t,fontfamily=B,fontweight='semibold',fontsize=26,color=NV,va='center')
ax.add_patch(Rectangle((80,884),1440,1,color='#DCE3EA'))
ax.text(80,922,'Los G. 680 son un cálculo de Energías LATAM. Precios y fechas: Petropar y decretos del Poder Ejecutivo.',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('sm27-web.png',facecolor='white'); Image.open('sm27-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
