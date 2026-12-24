# Placa web · el rio iguala el record de 1983 · 24/12/2026
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; NV='#0C1A29'; RD='#C0252D'; GR='#3A7D44'; MU='#4A5B6C'; SO='#F0F4F8'
def rb(ax,x,y,w,h,c,r=10): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
ID='2026-12-24-rio-paraguay-iguala-record-1983-9-01-metros-puertos-fuera-de-servicio-villeta-combustible'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
NB='\u00a0'
ax.text(80,72,'CRECIDA DEL RÍO PARAGUAY · 24 DE DICIEMBRE DE 2026, 17:00',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'9,01 METROS: EL RÍO IGUALÓ EL RÉCORD DE 1983',fontfamily=BB,fontsize=68,color=NV,va='center')
ax.text(80,214,'Y siete terminales privadas ya están fuera de servicio.',fontfamily=B,fontsize=22,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
ax.text(80,305,'ASÍ ESTÁN 30 TERMINALES PRIVADAS',fontfamily=BB,fontsize=40,color=NV,va='center')
E=[('#3A7D44',15,'Operan','15'),('#D98E04',3,'Operan a medias','3'),(RD,7,'Fuera de servicio','7'),('#B8C4D0',5,'Sin información','5')]
cols=[c for c,n,_,_ in E for _ in range(n)]
for k,c in enumerate(cols): rb(ax,80+(k%10)*82,350+(k//10)*82,68,68,c,10)
for k,(c,n,t,v) in enumerate(E):
    x=80+(k%2)*420; y=655+(k//2)*110
    ax.add_patch(Rectangle((x,y-38),8,76,color=c)); ax.text(x+30,y+4,v,fontfamily=BB,fontsize=60,color=NV,va='center'); ax.text(x+110,y,t,fontfamily=B,fontweight='semibold',fontsize=25,color=NV,va='center')
rb(ax,960,290,560,550,SO,12); ax.add_patch(Rectangle((960,290),8,550,color=RD))
ax.text(1000,335,'CUÁNTO MARGEN QUEDA',fontfamily=BB,fontsize=44,color=NV,va='center')
for k,(p,q,d) in enumerate([('VILLETA','50 A 60 CENTÍMETROS','Ahí va la carga que se deriva'),('PILAR','CASI 2 METROS','La última opción'),('PICO PREVISTO','9,50 A 9,70 METROS','En Asunción, del 26/12 al 5/1')]):
    y=405+k*150
    ax.text(1000,y,p,fontfamily=B,fontweight='semibold',fontsize=18,color=GR,va='center'); ax.text(1000,y+50,q,fontfamily=BB,fontsize=46,color=RD if k==0 else NV,va='center'); ax.text(1000,y+92,d,fontfamily=B,fontsize=21,color=MU,va='center')
ax.add_patch(Rectangle((80,884),1440,1,color='#DCE3EA'))
ax.text(80,922,'Terminales: situación del 24/12 a la mañana. Datos: ANNP, armadores fluviales (CAFyM) y Dirección de Meteorología e Hidrología.',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('re24-web.png',facecolor='white'); Image.open('re24-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
