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
ID='2026-12-12-etanol-paraguay-corte-suprema-inpasa-cuota-50-cana-de-azucar-biocap'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
ax.text(80,72,'BIOCOMBUSTIBLES · PARAGUAY',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'ETANOL: LA CUOTA DE CAÑA NO RIGE PARA INPASA',fontfamily=BB,fontsize=60,color=NV,va='center')
ax.text(80,214,'La Corte hizo lugar a su acción de inconstitucionalidad, según informó BIOCAP.',fontfamily=B,fontsize=23,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
ax.text(80,296,'DE DÓNDE SALIÓ EL ETANOL PARAGUAYO · ENERO A OCTUBRE DE 2026',fontfamily=B,fontweight='bold',fontsize=20,color=MU,va='center')
W_=1440; wc=W_*0.847
rb(ax,80,326,wc-4,120,NV,8); rb(ax,80+wc+4,326,W_-wc-4,120,GR,8)
ax.text(110,372,'84,7 %',fontfamily=BB,fontsize=64,color='white',va='center')
ax.text(110,422,'CEREALES',fontfamily=B,fontweight='bold',fontsize=20,color='#C9D4DF',va='center')
ax.text(80+wc+24,372,'15,3 %',fontfamily=BB,fontsize=52,color='white',va='center')
ax.text(80+wc+24,422,'CAÑA',fontfamily=B,fontweight='bold',fontsize=20,color='white',va='center')
ax.text(80,484,'LO QUE PIDE LA LEY N.º 7357/2024 PARA EL ETANOL DE LA MEZCLA',fontfamily=B,fontweight='bold',fontsize=20,color=MU,va='center')
rb(ax,80,514,W_/2-4,84,SO,8); rb(ax,80+W_/2+4,514,W_/2-4,84,GR,8)
ax.text(110,556,'Hasta 50 % de otros orígenes',fontfamily=B,fontweight='bold',fontsize=24,color=NV,va='center')
ax.text(80+W_/2+34,556,'Al menos 50 % de caña de azúcar',fontfamily=B,fontweight='bold',fontsize=24,color='white',va='center')
rb(ax,80,632,1440,168,NV,10)
for i,(k,d1,d2) in enumerate([('686,87 MILLONES','de litros producidos','en diez meses'),('422,30 MILLONES','de litros vendidos','en el mercado interno'),('SOLO INPASA','el fallo no deroga la cuota','para el resto del mercado')]):
    x=120+i*470
    ax.text(x,684,k,fontfamily=BB,fontsize=42,color='#6DBB78',va='center')
    ax.text(x,734,d1,fontfamily=B,fontweight='semibold',fontsize=20,color='white',va='center')
    ax.text(x,764,d2,fontfamily=B,fontweight='semibold',fontsize=20,color='white',va='center')
ax.text(80,856,'En el surtidor no cambia nada: el 50 % es sobre el origen del etanol, no sobre la mezcla.',fontfamily=B,fontweight='semibold',fontsize=21,color=NV,va='center')
ax.add_patch(Rectangle((80,888),1440,1,color='#DCE3EA'))
ax.text(80,922,'Datos: Cámara Paraguaya de Biocombustibles y Energías Renovables (BIOCAP). La sentencia aún no está publicada.',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('et12-web.png',facecolor='white'); Image.open('et12-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
