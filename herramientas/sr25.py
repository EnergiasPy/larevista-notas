# Placa web · el rio supera el record de 1983 · 25/12/2026 · 24/12/2026
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; NV='#0C1A29'; RD='#C0252D'; GR='#3A7D44'; MU='#4A5B6C'; SO='#F0F4F8'
def rb(ax,x,y,w,h,c,r=10): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
ID='2026-12-25-rio-paraguay-supera-record-historico-1983-9-02-metros-asuncion-bajante-2024-combustible'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
NB='\u00a0'
ax.text(80,72,'CRECIDA DEL RÍO PARAGUAY · 24 DE DICIEMBRE DE 2026, 21:00',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'9,02 METROS: EL RÍO SUPERÓ EL RÉCORD DE 1983',fontfamily=BB,fontsize=68,color=NV,va='center')
ax.text(80,214,'Es la mayor altura medida en Asunción. Hace 26 meses marcaba una bajante récord.',fontfamily=B,fontsize=22,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
ax.text(80,305,'LAS GRANDES CRECIDAS EN ASUNCIÓN',fontfamily=BB,fontsize=40,color=NV,va='center')
D=[('2026',9.02,'9,02'),('1983',9.01,'9,01'),('1905',8.80,'8,80'),('1992',8.55,'8,55'),('2015',7.88,'7,88'),('2019',7.58,'7,58')]
for k,(a_,v,t) in enumerate(D):
    y=350+k*82; w=v/9.02*560; c=RD if k==0 else '#9FB3C8'
    ax.text(80,y+31,a_,fontfamily=BB,fontsize=44,color=NV,va='center')
    rb(ax,190,y,w,62,c,8)
    ax.text(190+w+18,y+31,t+' m',fontfamily=B,fontweight='bold',fontsize=27,color=RD if k==0 else NV,va='center')
rb(ax,960,290,560,550,SO,12); ax.add_patch(Rectangle((960,290),8,550,color=RD))
ax.text(1000,335,'DE UN EXTREMO AL OTRO',fontfamily=BB,fontsize=44,color=NV,va='center')
for k,(p,q,d) in enumerate([('28 DE OCTUBRE DE 2024','1,47 METROS BAJO CERO','La bajante más grande hasta ese día'),('24 DE DICIEMBRE DE 2026','9,02 METROS','La crecida más grande medida'),('LA DIFERENCIA','10,49 METROS','En menos de 26 meses')]):
    y=405+k*150
    ax.text(1000,y,p,fontfamily=B,fontweight='semibold',fontsize=18,color=GR,va='center'); ax.text(1000,y+50,q,fontfamily=BB,fontsize=46,color=RD if k==2 else NV,va='center'); ax.text(1000,y+92,d,fontfamily=B,fontsize=21,color=MU,va='center')
ax.add_patch(Rectangle((80,884),1440,1,color='#DCE3EA'))
ax.text(80,922,'Alturas en el Puerto de Asunción. Datos: Administración Nacional de Navegación y Puertos (ANNP).',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('sr25-web.png',facecolor='white'); Image.open('sr25-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
