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
ID='2026-12-14-precio-bencina-diesel-chile-topes-ley-21857-hasta-abril-2027'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#0039A6','#FFFFFF','#D52B1E')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
ax.text(80,72,'REGIÓN · CHILE',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'CHILE: BENCINA Y DIÉSEL CON TECHO HASTA ABRIL',fontfamily=BB,fontsize=58,color=NV,va='center')
ax.text(80,214,'La Ley 21.857 limita el impuesto específico hasta el 7 de abril de 2027.',fontfamily=B,fontsize=23,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
ax.text(80,292,'VARIACIÓN INFORMADA POR ENAP (PESOS CHILENOS POR LITRO)',fontfamily=B,fontweight='bold',fontsize=20,color=MU,va='center')
z=480; sc=1.05
ax.add_patch(Rectangle((80,z),1440,2,color='#B8C4D0'))
wk=[('JUE. 12/11',38.7,41.9),('JUE. 19/11',-38.7,-141.9),('JUE. 3/12',-33.5,0),('JUE. 10/12',0,0)]
for i,(d,g,dz) in enumerate(wk):
    x0=170+i*340
    for j,(v,c) in enumerate([(g,NV),(dz,RD)]):
        x=x0+j*120; h=abs(v)*sc
        if v!=0: rb(ax,x,z-h if v>0 else z+2,100,h,c,6)
        lab=('+' if v>0 else '−' if v<0 else '')+f'{abs(v):.1f}'.replace('.',',') if v!=0 else '0'
        ax.text(x+50,(z-h-24) if v>0 else (z+h+28 if v<0 else z-24),lab,fontfamily=BB,fontsize=30,color=c,ha='center',va='center')
    ax.text(x0+110,350,d,fontfamily=B,fontweight='bold',fontsize=18,color=NV,ha='center',va='center')
rb(ax,1290,530,22,22,NV,4); ax.text(1322,541,'Bencinas',fontfamily=B,fontsize=18,color=NV,va='center')
rb(ax,1290,566,22,22,RD,4); ax.text(1322,577,'Diésel',fontfamily=B,fontsize=18,color=NV,va='center')
rb(ax,80,682,1440,128,NV,10)
for i,(k,d1) in enumerate([('7/4/2027','hasta esa fecha rigen los topes'),('−$ 100/L','diésel bajo la referencia del 5/11'),('31/12','vence el ISC en cero del gasoil en PY')]):
    x=120+i*470
    ax.text(x,730,k,fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
    ax.text(x,776,d1,fontfamily=B,fontweight='semibold',fontsize=18,color='white',va='center')
ax.text(80,856,'Las variaciones son mayoristas estimadas: cada estación puede trasladarlas de forma distinta.',fontfamily=B,fontweight='semibold',fontsize=20,color=NV,va='center')
ax.add_patch(Rectangle((80,888),1440,1,color='#DCE3EA'))
ax.text(80,922,'Datos: ENAP y Ley 21.857 (Diario Oficial, 17/11/2026).',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('cl14-web.png',facecolor='white'); Image.open('cl14-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
