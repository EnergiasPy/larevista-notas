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
ID='2026-12-13-uruguay-estaciones-de-servicio-autos-electricos-cargadores-ute-unvenu'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#0038A8','#FFFFFF','#FCD116')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
ax.text(80,72,'REGIÓN · URUGUAY',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'URUGUAY: EL AUTO ELÉCTRICO LE RESTA VENTAS A LA ESTACIÓN',fontfamily=BB,fontsize=52,color=NV,va='center')
ax.text(80,214,'Las ventas de eléctricos se duplicaron y las estaciones piden entrar al negocio de la carga.',fontfamily=B,fontsize=23,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
cards_=[('23.581','autos y SUV eléctricos','vendidos de enero a octubre','+116 % contra 2025',GR),('553','puntos de carga de UTE','la empresa estatal','meta: 1.000 a fines de 2027',NV),('80 %','de las cargas se hace','en el domicilio','según el Ministerio de Industria',RD)]
for i,(k,t1,t2,t3,col) in enumerate(cards_):
    x=80+i*486
    rb(ax,x,290,468,300,SO,10); ax.add_patch(Rectangle((x,290),8,300,color=col))
    ax.text(x+40,370,k,fontfamily=BB,fontsize=96,color=col,va='center')
    ax.text(x+40,456,t1,fontfamily=B,fontweight='bold',fontsize=22,color=NV,va='center')
    ax.text(x+40,488,t2,fontfamily=B,fontweight='semibold',fontsize=20,color=NV,va='center')
    ax.text(x+40,548,t3,fontfamily=B,fontsize=18,color=MU,va='center')
rb(ax,80,628,1440,172,NV,10)
for i,(k,d1,d2) in enumerate([('1.000','empleos en riesgo','a mediano plazo, según Unvenu'),('100','estaciones o empresas','podrían cerrar'),('SIN ACUERDO','sobre el margen','de la carga eléctrica')]):
    x=120+i*470
    ax.text(x,682,k,fontfamily=BB,fontsize=46,color='#6DBB78',va='center')
    ax.text(x,734,d1,fontfamily=B,fontweight='semibold',fontsize=20,color='white',va='center')
    ax.text(x,764,d2,fontfamily=B,fontweight='semibold',fontsize=20,color='white',va='center')
ax.text(80,856,'UTE instala, es dueña y opera los cargadores. Las estaciones piden un margen para participar.',fontfamily=B,fontweight='semibold',fontsize=20,color=NV,va='center')
ax.add_patch(Rectangle((80,888),1440,1,color='#DCE3EA'))
ax.text(80,922,'Datos: ACAU, UTE, Ministerio de Industria y Unión de Vendedores de Nafta del Uruguay (Unvenu).',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('uy13-web.png',facecolor='white'); Image.open('uy13-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
