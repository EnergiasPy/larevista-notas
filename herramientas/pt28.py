# Placa web · río en 9,20 m y el umbral del 75 % de los puertos · 28/12/2026
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; NV='#0C1A29'; RD='#C0252D'; GR='#3A7D44'; MU='#4A5B6C'; SO='#F0F4F8'
def rb(ax,x,y,w,h,c,r=10): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
ID='2026-12-28-rio-paraguay-9-20-metros-75-por-ciento-puertos-fuera-de-servicio-cafym-combustible-villeta'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
NB='\u00a0'
ax.text(80,72,'RÍO PARAGUAY · ASUNCIÓN · 28 DE DICIEMBRE DE 2026',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'A 30 CENTÍMETROS DEL UMBRAL DE LOS PUERTOS',fontfamily=BB,fontsize=66,color=NV,va='center')
ax.text(80,214,'Con 9,50 a 9,70 m, cerca del 75 % de los puertos podría quedar fuera de servicio, según los armadores.',fontfamily=B,fontsize=21,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
# regla horizontal de 8,80 a 9,80
x0,x1,y=140,1460,520
def X(m): return x0+(m-8.8)/(9.8-8.8)*(x1-x0)
ax.add_patch(Rectangle((x0,y-14),x1-x0,28,color='#DCE3EA'))
ax.add_patch(Rectangle((X(9.5),y-14),X(9.7)-X(9.5),28,color=RD,alpha=.85))
ax.add_patch(Rectangle((x0,y-14),X(9.2)-x0,28,color='#2F6FB3'))
for m in [8.8,9.0,9.2,9.4,9.6,9.8]:
    ax.add_patch(Rectangle((X(m)-1,y+14),2,14,color=MU)); ax.text(X(m),y+52,('%.2f'%m).replace('.',','),fontfamily=B,fontsize=20,color=MU,ha='center',va='center')
ax.add_patch(Rectangle((X(9.2)-3,y-70),6,84,color=NV))
ax.text(X(9.2),y-170,'9,20 M',fontfamily=BB,fontsize=84,color=NV,ha='center',va='center')
ax.text(X(9.2),y-96,'domingo 27, 18:30',fontfamily=B,fontweight='semibold',fontsize=22,color=MU,ha='center',va='center')
ax.text(X(9.6),y-58,'UMBRAL: 9,50 A 9,70',fontfamily=BB,fontsize=36,color=RD,ha='center',va='center')
ax.add_patch(Rectangle((X(9.01)-2,y-40),4,54,color=MU)); ax.text(X(9.01),y-58,'récord de 1983: 9,01',fontfamily=B,fontsize=19,color=MU,ha='center',va='center')
C=[('9,60 M','Pronóstico oficial para Asunción',RD),('75 %','De los puertos, en riesgo',RD),('0','Faltantes de combustible',GR)]
for k,(big,t,c) in enumerate(C):
    x=80+k*487; yy=650
    rb(ax,x,yy,466,190,SO,12); ax.add_patch(Rectangle((x,yy),8,190,color=c))
    ax.text(x+36,yy+72,big,fontfamily=BB,fontsize=76,color=c if c==RD else NV,va='center')
    ax.text(x+38,yy+148,t,fontfamily=B,fontsize=21,color=MU,va='center')
ax.add_patch(Rectangle((80,884),1440,1,color='#DCE3EA'))
ax.text(80,922,'Datos: ANNP, Centro de Armadores Fluviales y Marítimos del Paraguay y Mesa Técnica Hidrometeorológica.',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('pt28-web.png',facecolor='white'); Image.open('pt28-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
