# Placa web · Petropar G. 500 Navidad · 23/12/2026
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; NV='#0C1A29'; RD='#C0252D'; GR='#3A7D44'; MU='#4A5B6C'; SO='#F0F4F8'
def rb(ax,x,y,w,h,c,r=10): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
ID='2026-12-23-petropar-baja-500-guaranies-navidad-precios-diesel-naftas-23-al-27-diciembre-estaciones-adheridas'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
ax.text(80,72,'MERCADO Y PRECIOS · PARAGUAY',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'PETROPAR BAJA G. 500 POR LITRO POR NAVIDAD',fontfamily=BB,fontsize=66,color=NV,va='center')
ax.text(80,214,'Todos los combustibles, del miércoles 23 al domingo 27 de diciembre, en 188 estaciones adheridas.',fontfamily=B,fontsize=22,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
P=[('DIÉSEL PORÃ',8685,8185),('DIÉSEL MBARETE',11095,10595),('KAPE 88',6690,6190),('OIKOITE 93',7190,6690),('ARATIRI 97',8690,8190),('ECOFLEX 85',7330,6830)]
f=lambda v:f'{v:,}'.replace(',','.')
for k,(n,a,d) in enumerate(P):
    x=80+(k%3)*490; y=280+(k//3)*250
    rb(ax,x,y,460,226,SO,10); ax.add_patch(Rectangle((x,y),8,226,color=GR))
    ax.text(x+36,y+42,n,fontfamily=B,fontweight='bold',fontsize=22,color=MU,va='center')
    ax.text(x+36,y+122,'G. '+f(d),fontfamily=BB,fontsize=84,color=NV,va='center')
    ax.text(x+36,y+190,'Antes: G. '+f(a),fontfamily=B,fontweight='semibold',fontsize=21,color=MU,va='center')
ax.text(80,826,'Los G. 500 equivalen al 80 % de lo que gana una estación por litro de diésel común (margen de 7,2 %, según Apesa).'.replace(' %','\u00a0%'),fontfamily=B,fontweight='semibold',fontsize=21,color=NV,va='center')
ax.add_patch(Rectangle((80,872),1440,1,color='#DCE3EA'))
ax.text(80,910,'Precios por litro con IVA incluido. Datos: Petropar y Presidencia de la República (22/12/2026).',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('np23-web.png',facecolor='white'); Image.open('np23-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
