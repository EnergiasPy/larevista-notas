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
ax.text(76,148,'PARO DE TRANSPORTE EN BOLIVIA DESDE EL LUNES',fontfamily=BB,fontsize=58,color=NV,va='center')
ax.text(80,214,'Hoy a las 11:00 de Paraguay se reúnen el Gobierno y los choferes: es la última instancia',fontfamily=B,fontsize=23,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))

def card(x,w,k,big,t1,t2,col,fs=84):
    rb(ax,x,290,w,258,SO,10); ax.add_patch(Rectangle((x,290),8,258,color=col))
    ax.text(x+40,340,k,fontfamily=B,fontweight='bold',fontsize=20,color=MU,va='center')
    ax.text(x+40,422,big,fontfamily=BB,fontsize=fs,color=col,va='center')
    if k=='EL LITRO DE DIÉSEL': ax.text(x+40+300,432,'Bs',fontfamily=B,fontweight='bold',fontsize=40,color=col,va='center')
    ax.text(x+40,496,t1,fontfamily=B,fontweight='semibold',fontsize=20,color=NV,va='center')
    ax.text(x+40,526,t2,fontfamily=B,fontweight='semibold',fontsize=20,color=NV,va='center')
card(80,450,'ARRANCA','00:00','del lunes 30, paro general','indefinido del transporte',RD)
card(570,450,'EL LITRO DE DIÉSEL','20,57','bolivianos, desde el 24 de','noviembre: unos USD 1,75',RD)
card(1060,460,'LA SUBA','+14,6 %','en una sola noche: de','Bs 17,95 a Bs 20,57',RD)

rb(ax,80,580,1440,240,NV,10)
ax.text(120,628,'LA FRONTERA DEL CHACO, AL REVÉS QUE SIEMPRE',fontfamily=BB,fontsize=32,color='#6DBB78',va='center')
for i,(seg,val,det1,det2) in enumerate([('BOLIVIA','USD 1,75','20,57 bolivianos por litro','con el nuevo esquema de precios'),
                                        ('PARAGUAY','USD 1,40','G. 8.940 a G. 8.990','el diésel común'),
                                        ('EL PASO','24 HORAS','Infante Rivarola–Cañada Oruro','sin cierres anunciados')]):
    x=120+i*470
    ax.text(x,680,seg,fontfamily=B,fontweight='bold',fontsize=18,color='#9FB3C8',va='center')
    ax.text(x,726,val,fontfamily=BB,fontsize=46,color='white',va='center')
    ax.text(x,762,det1,fontfamily=B,fontweight='semibold',fontsize=17,color='#C9D4DF',va='center')
    ax.text(x,790,det2,fontfamily=B,fontweight='semibold',fontsize=17,color='#C9D4DF',va='center')

ax.text(80,872,'LO CONFIRMADO',fontfamily=BB,fontsize=46,color=GR,va='center')
ax.text(415,872,'es un paro de transporte, no un cierre de fronteras: no se anunciaron bloqueos.',fontfamily=B,fontweight='semibold',fontsize=21,color=NV,va='center')
ax.add_patch(Rectangle((80,902),1440,1,color='#DCE3EA'))
ax.text(80,934,'Datos: Confederación de Choferes de Bolivia, vocería de la Presidencia de Bolivia, Decreto Supremo 5716 y precios de referencia de Paraguay.',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('bo29-web.png',facecolor='white'); Image.open('bo29-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
