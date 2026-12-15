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
ID='2026-12-15-precio-diesel-bolivia-hoy-bs-17-67-quinto-cambio-abastecimiento-surtidores'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#F9E300','#007934')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
ax.text(80,72,'REGIÓN · BOLIVIA',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'DIÉSEL EN BOLIVIA: 17,67 BOLIVIANOS EL LITRO',fontfamily=BB,fontsize=64,color=NV,va='center')
ax.text(80,214,'Quinto cambio desde el 24 de noviembre. El abastecimiento se normaliza tras los bloqueos.',fontfamily=B,fontsize=23,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
vals=[('24 NOV.',20.57,RD),('30 NOV.',18.86,NV),('4 DIC.',18.55,NV),('10 DIC.',17.83,NV),('15 DIC.',17.67,GR)]
base_y=780; x0=110; bw=200; gap=88
for i,(lab,v,c) in enumerate(vals):
    x=x0+i*(bw+gap); h=(v-14)*56
    rb(ax,x,base_y-h,bw,h,c,8)
    ax.text(x+bw/2,base_y-h-42,('%.2f'%v).replace('.',','),fontfamily=BB,fontsize=58,color=c,va='center',ha='center')
    ax.text(x+bw/2,base_y+34,lab,fontfamily=B,fontweight='bold',fontsize=22,color=NV,va='center',ha='center')
ax.add_patch(Rectangle((80,base_y),1440,2,color='#DCE3EA'))
yl=base_y-(17.90-14)*56
ax.plot([80,1520],[yl,yl],color=RD,lw=2,ls=(0,(6,5)))
ax.plot([1120,1190],[300,300],color=RD,lw=2,ls=(0,(6,5))); ax.text(1520,300,'Bs 17,90 previstos en el acta',fontfamily=B,fontweight='bold',fontsize=18,color=RD,va='center',ha='right')
ax.text(80,300,'Bs por litro',fontfamily=B,fontweight='semibold',fontsize=18,color=MU,va='center')
ax.text(80,892,'−14,1 %',fontfamily=BB,fontsize=46,color=GR,va='center')
ax.text(250,892,'desde el pico del 24 de noviembre. Unos USD 1,50 por litro. La fórmula sigue vigente.',fontfamily=B,fontweight='semibold',fontsize=21,color=NV,va='center')
ax.add_patch(Rectangle((80,920),1440,1,color='#DCE3EA'))
ax.text(80,944,'Datos: Agencia Nacional de Hidrocarburos (ANH) de Bolivia. Las barras no arrancan en cero.',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('bo15-web.png',facecolor='white'); Image.open('bo15-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
