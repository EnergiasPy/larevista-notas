# Placa web · puertos y combustible con el rio a 9 m · 24/12/2026
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; NV='#0C1A29'; RD='#C0252D'; GR='#3A7D44'; MU='#4A5B6C'; SO='#F0F4F8'
def rb(ax,x,y,w,h,c,r=10): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
ID='2026-12-24-puertos-rio-paraguay-9-metros-que-pasa-con-el-combustible-terminales-villeta-san-antonio-pilar'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
NB='\u00a0'
ax.text(80,72,'CRECIDA DEL RÍO PARAGUAY · 24 DE DICIEMBRE DE 2026',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'A 11 CENTÍMETROS DE COMPLICAR A LOS PUERTOS',fontfamily=BB,fontsize=68,color=NV,va='center')
ax.text(80,214,'Altura del río en Asunción. Buena parte del combustible de Paraguay entra por el río.',fontfamily=B,fontsize=22,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
# escala: 8,40 m en y=840; 9,80 m en y=290
def Y(m): return 840-(m-8.4)*(550/1.4)
X0,X1=80,900
ax.add_patch(Rectangle((X0,Y(8.89)),X1-X0,840-Y(8.89),color='#CFE0F0'))
ax.add_patch(Rectangle((X0,Y(9.70)),X1-X0,Y(9.50)-Y(9.70),color='#F6D9DB'))
for m,c,lw in ((8.89,'#2C6DA8',4),(9.0,RD,4)): ax.plot([X0,X1],[Y(m)]*2,color=c,lw=lw)
ax.text(X0+24,(Y(9.5)+Y(9.7))/2,'9,50 A 9,70 METROS',fontfamily=BB,fontsize=40,color=NV,va='center')
ax.text(X1-24,(Y(9.5)+Y(9.7))/2,'pico previsto, 26/12 al 5/1',fontfamily=B,fontweight='semibold',fontsize=20,color=MU,va='center',ha='right')
ax.text(X0+24,Y(9.0)-36,'9 METROS',fontfamily=BB,fontsize=48,color=RD,va='center')
ax.text(X1-24,Y(9.0)-34,'algunos puertos quedarían restringidos',fontfamily=B,fontweight='semibold',fontsize=20,color=NV,va='center',ha='right')
ax.text(X0+24,Y(8.89)+60,'8,89 METROS',fontfamily=BB,fontsize=60,color='#1F4F7C',va='center')
ax.text(X1-24,Y(8.89)+60,'miércoles 23/12, 17:30',fontfamily=B,fontweight='semibold',fontsize=20,color=NV,va='center',ha='right')
rb(ax,960,290,560,550,SO,12); ax.add_patch(Rectangle((960,290),8,550,color=RD))
ax.text(1000,335,'LO QUE FALTA SABER',fontfamily=BB,fontsize=44,color=NV,va='center')
for k,(p,q) in enumerate([('¿Para cuántos días hay','gasoil y naftas?'),('¿Qué terminales descargan','con el río a 9,50 metros?'),('¿Hay plan para traer','producto por ruta?')]):
    y=415+k*98
    ax.text(1000,y,str(k+1),fontfamily=BB,fontsize=56,color=RD,va='center'); ax.text(1050,y-15,p,fontfamily=B,fontweight='semibold',fontsize=23,color=NV,va='center'); ax.text(1050,y+19,q,fontfamily=B,fontweight='semibold',fontsize=23,color=NV,va='center')
ax.add_patch(Rectangle((1000,684),480,1,color='#C9D4DF'))
ax.text(1000,740,'8,8 MILLONES DE LITROS',fontfamily=BB,fontsize=46,color=NV,va='center')
ax.text(1000,794,'vendió el mercado por día en noviembre',fontfamily=B,fontsize=21,color=MU,va='center')
ax.add_patch(Rectangle((80,884),1440,1,color='#DCE3EA'))
ax.text(80,922,'Datos: ANNP, armadores fluviales (CAFyM), Dirección de Meteorología e Hidrología y MIC.',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('pu24-web.png',facecolor='white'); Image.open('pu24-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
