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
ID='2026-12-11-ueno-bank-segunda-licitacion-bcp-prorroga-temporal-cuando-llegan-fondos'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
ax.text(80,72,'FINANZAS · PARAGUAY',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'UENO BANK: EL TEMPORAL ATRASÓ EL CALENDARIO',fontfamily=BB,fontsize=62,color=NV,va='center')
ax.text(80,214,'La segunda licitación se prorrogó y la primera tanda todavía no llegó a los clientes.',fontfamily=B,fontsize=23,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
items=[('LUN 7 DIC.','PRIMERA','ADJUDICACIÓN','10 entidades,|unos USD 213 millones',NV),('MAR 8 DIC.','TEMPORAL','','Cortes de luz,|internet y sistemas',RD),('VIE 11 DIC.','CIERRE DE','OFERTAS','Segunda licitación;|vencía el 9',NV),('VIE 18 DIC.','SIN INTERESES','POR MORA','Hasta ese día, para|deudores de ueno',GR)]
w=345; g=20
ax.add_patch(Rectangle((80,318),1440,4,color='#DCE3EA'))
for i,(d,t1,t2,sub,col) in enumerate(items):
    x=80+i*(w+g)
    ax.add_patch(plt.Circle((x+22,320),16,color=col,zorder=5))
    rb(ax,x,360,w,236,SO,10); ax.add_patch(Rectangle((x,360),8,236,color=col))
    ax.text(x+34,400,d,fontfamily=B,fontweight='bold',fontsize=21,color=MU,va='center')
    ax.text(x+34,448,t1,fontfamily=BB,fontsize=44,color=col,va='center')
    ax.text(x+34,494,t2,fontfamily=BB,fontsize=44,color=col,va='center')
    for j,l in enumerate(sub.split('|')): ax.text(x+34,548+j*26,l,fontfamily=B,fontweight='semibold',fontsize=18,color=NV,va='center')
rb(ax,80,622,1440,178,NV,10)
for i,(k,d1,d2) in enumerate([('3 DÍAS','tiene cada entidad para','contactar al cliente tras la firma'),('CUOTAS','de noviembre y diciembre,','al final del préstamo'),('SIN FECHA','oficial de pago','por cliente')]):
    x=120+i*470
    ax.text(x,674,k,fontfamily=BB,fontsize=50,color='#6DBB78',va='center')
    ax.text(x,730,d1,fontfamily=B,fontweight='semibold',fontsize=20,color='white',va='center')
    ax.text(x,760,d2,fontfamily=B,fontweight='semibold',fontsize=20,color='white',va='center')
ax.text(80,856,'Para la estación: no cuentes esa plata para la compra de fin de año.',fontfamily=B,fontweight='semibold',fontsize=21,color=NV,va='center')
ax.add_patch(Rectangle((80,888),1440,1,color='#DCE3EA'))
ax.text(80,922,'Datos: Banco Central del Paraguay y Superintendencia de Bancos.',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('ue11-web.png',facecolor='white'); Image.open('ue11-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
