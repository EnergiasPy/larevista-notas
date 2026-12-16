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
ID='2026-12-16-autos-electricos-paraguay-2026-importacion-cadam-puntos-de-carga-estaciones'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
ax.text(80,72,'MOVILIDAD ELÉCTRICA · PARAGUAY',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'AUTOS ELÉCTRICOS: CASI EL DOBLE EN 2026',fontfamily=BB,fontsize=62,color=NV,va='center')
ax.text(80,214,'Eléctricos puros 0 km importados: 858 en todo 2025 y unos 1.600 entre enero y octubre de 2026.',fontfamily=B,fontsize=23,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
ORG='#F08C28'
groups=[('2025 · AÑO COMPLETO',[('Híbridos',3191,ORG,'3.191'),('Eléctricos puros',858,GR,'858')]),('2026 · ENERO A OCTUBRE',[('Híbridos',7000,ORG,'≈ 7.000'),('Eléctricos puros',1600,GR,'≈ 1.600')])]
sc=0.105; base_y=780
for gi,(gname,rows) in enumerate(groups):
    gx=120+gi*720
    ax.text(gx,300,gname,fontfamily=B,fontweight='bold',fontsize=20,color=NV,va='center')
    for j,(lab,v,c,l) in enumerate(rows):
        x=gx+j*300; h=v*sc*0.5
        rb(ax,x,base_y-h,220,h,c,8)
        ax.text(x+110,base_y-h-34,l,fontfamily=BB,fontsize=50,color=c,ha='center',va='center')
        ax.text(x+110,base_y+30,lab,fontfamily=B,fontweight='bold',fontsize=19,color=NV,ha='center',va='center')
ax.add_patch(Rectangle((80,base_y),1440,2,color='#DCE3EA'))
ax.text(80,860,'Electrificados: 10,5 % de los 0 km en 2025 y cerca de 18 % en 2026. Los autos a combustión siguen siendo más de 8 de cada 10.',fontfamily=B,fontweight='semibold',fontsize=19,color=NV,va='center')
ax.add_patch(Rectangle((80,890),1440,1,color='#DCE3EA'))
ax.text(80,922,'Datos: CADAM, vehículos 0 km. Cifras de 2026 por tipo: cálculo propio con los porcentajes de CADAM.',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('ev16-web.png',facecolor='white'); Image.open('ev16-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
