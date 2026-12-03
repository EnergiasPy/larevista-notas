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
ID='2026-12-03-stock-caacupe-31-diciembre-dos-compras-lineas-credito'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
ax.text(80,72,'COMBUSTIBLES Y EESS · PARAGUAY',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'DOS COMPRAS DE STOCK, UNA SOLA LÍNEA',fontfamily=BB,fontsize=70,color=NV,va='center')
ax.text(80,214,'Caacupé y el 31 de diciembre empujan a cargar más. Las dos salen del mismo bolsillo.',fontfamily=B,fontsize=23,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))

def card(x,w,k,big,t1,t2,col,fs=84):
    rb(ax,x,290,w,258,SO,10); ax.add_patch(Rectangle((x,290),8,258,color=col))
    ax.text(x+40,340,k,fontfamily=B,fontweight='bold',fontsize=20,color=MU,va='center')
    ax.text(x+40,422,big,fontfamily=BB,fontsize=fs,color=col,va='center')
    ax.text(x+40,496,t1,fontfamily=B,fontweight='semibold',fontsize=20,color=NV,va='center')
    ax.text(x+40,526,t2,fontfamily=B,fontweight='semibold',fontsize=20,color=NV,va='center')
card(80,450,'ÚLTIMA ENTREGA CÓMODA','VIERNES 4','después, 70 horas sin','cisternas en la PY02',RD,fs=66)
card(570,450,'SEGUNDA COMPRA DEL MES','31 DIC','último día del ISC en cero:','el 1 de enero vuelven G. 680',RD,fs=72)
card(1060,460,'LO QUE LAS SEPARA','23 DÍAS','y la misma línea de crédito','paga las dos',NV,fs=72)

rb(ax,80,586,1440,214,NV,10)
ax.text(120,636,'LO QUE CAMBIÓ A FAVOR Y LO QUE CAMBIÓ EN CONTRA',fontfamily=BB,fontsize=32,color='#6DBB78',va='center')
for i,(t,d1,d2) in enumerate([('EL LITRO, ANTES','G. 9.285','hasta el 12/11'),
                              ('EL LITRO, HOY','G. 8.685','G. 600 menos'),
                              ('CADA 10.000 LITROS','G. 6 MILL.','menos de plata parada'),
                              ('LAS LÍNEAS DE CRÉDITO','TOPEADAS','según Apesa')]):
    x=120+i*352
    ax.text(x,692,t,fontfamily=B,fontweight='bold',fontsize=21,color='white',va='center')
    ax.text(x,742,d1,fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
    ax.text(x,776,d2,fontfamily=B,fontweight='semibold',fontsize=17,color='#C9D4DF',va='center')

ax.text(80,856,'SI HAY QUE ELEGIR',fontfamily=BB,fontsize=46,color=GR,va='center')
ax.text(468,856,'gana Caacupé: es venta segura. La del 31 es una apuesta a que no prorroguen.',fontfamily=B,fontweight='semibold',fontsize=21,color=NV,va='center')
ax.add_patch(Rectangle((80,888),1440,1,color='#DCE3EA'))
ax.text(80,922,'Datos: Resolución N° 1756 del MOPC, Decreto N° 7298, precios del Diésel Porã de Petropar y Víctor Yambay (Apesa) a Energías LATAM.',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('stock03-web.png',facecolor='white'); Image.open('stock03-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
