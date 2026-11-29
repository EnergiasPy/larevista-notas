import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; NV='#0C1A29'; RD='#C0252D'; GR='#3A7D44'; MU='#4A5B6C'; SO='#F0F4F8'
def rb(ax,x,y,w,h,c,r=10): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
ID='2026-11-29-paro-bolivia-lunes-frontera-chaco-infante-rivarola'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#F9E300','#007934')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.text(80,72,'REGIÓN · BOLIVIA',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'PARO EN BOLIVIA: NO HUBO DIÁLOGO',fontfamily=BB,fontsize=64,color=NV,va='center')
ax.text(80,214,'La reunión que convocó el Gobierno para las 10:00 en La Paz no se instaló',fontfamily=B,fontsize=23,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))

def card(x,w,k,big,t1,t2,col,fs=84):
    rb(ax,x,290,w,258,SO,10); ax.add_patch(Rectangle((x,290),8,258,color=col))
    ax.text(x+40,340,k,fontfamily=B,fontweight='bold',fontsize=20,color=MU,va='center')
    ax.text(x+40,422,big,fontfamily=BB,fontsize=fs,color=col,va='center')
    if k=='EL LITRO DE DIÉSEL': ax.text(x+40+300,432,'Bs',fontfamily=B,fontweight='bold',fontsize=40,color=col,va='center')
    ax.text(x+40,496,t1,fontfamily=B,fontweight='semibold',fontsize=20,color=NV,va='center')
    ax.text(x+40,526,t2,fontfamily=B,fontweight='semibold',fontsize=20,color=NV,va='center')
card(80,450,'ARRANCA','00:00','del lunes 30, paro general','indefinido del transporte',RD)
card(570,450,'EL LITRO DE DIÉSEL','20,57','bolivianos: unos USD 1,75,','contra USD 1,40 en Paraguay',RD)
card(1060,460,'LA SUBA','+14,6 %','en una sola noche: de','Bs 17,95 a Bs 20,57',RD)

rb(ax,80,580,1440,240,NV,10)
ax.text(120,628,'EL PRECIO FIJO SE TERMINÓ: AHORA ES UNA FÓRMULA',fontfamily=BB,fontsize=32,color='#6DBB78',va='center')
for i,(seg,val,det1,det2) in enumerate([('CADA CUÁNTO CAMBIA','CADA SEMANA','La ANH recalcula el precio por','fórmula, no por decisión política'),
                                        ('QUÉ MIRA LA FÓRMULA','5 COMPONENTES','Precio internacional, logística,','inspección, tipo de cambio e impuestos'),
                                        ('EL LUNES','PUEDE BAJAR','YPFB anticipa tendencia a la baja,','sin variación oficial anunciada')]):
    x=120+i*470
    ax.text(x,680,seg,fontfamily=B,fontweight='bold',fontsize=18,color='#9FB3C8',va='center')
    ax.text(x,726,val,fontfamily=BB,fontsize=40,color='white',va='center')
    ax.text(x,762,det1,fontfamily=B,fontweight='semibold',fontsize=16,color='#C9D4DF',va='center')
    ax.text(x,790,det2,fontfamily=B,fontweight='semibold',fontsize=16,color='#C9D4DF',va='center')

ax.text(80,872,'LO CONFIRMADO',fontfamily=BB,fontsize=46,color=GR,va='center')
ax.text(415,872,'es un paro de transporte, no un cierre de fronteras: no se anunciaron bloqueos.',fontfamily=B,fontweight='semibold',fontsize=21,color=NV,va='center')
ax.add_patch(Rectangle((80,902),1440,1,color='#DCE3EA'))
ax.text(80,934,'Datos: Confederación de Choferes de Bolivia, YPFB, ANH, Ministerio de Trabajo de Bolivia, Decreto Supremo 5716 y precios de referencia de Paraguay.',fontfamily=B,fontsize=17,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('bo29-web.png',facecolor='white'); Image.open('bo29-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
