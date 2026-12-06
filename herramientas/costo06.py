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
ID='2026-12-06-cuanto-cuesta-abrir-estacion-servicio-paraguay-presupuesto'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
ax.text(80,72,'NEGOCIO DE LA ESTACIÓN · PARAGUAY',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'CUÁNTO CUESTA ABRIR UNA ESTACIÓN',fontfamily=BB,fontsize=70,color=NV,va='center')
ax.text(80,214,'La obra es solo la primera parte. El presupuesto no termina en el surtidor.',fontfamily=B,fontsize=23,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
def card(x,w,k,big,t1,t2,col,fs=84):
    rb(ax,x,290,w,258,SO,10); ax.add_patch(Rectangle((x,290),8,258,color=col))
    ax.text(x+40,340,k,fontfamily=B,fontweight='bold',fontsize=20,color=MU,va='center')
    ax.text(x+40,422,big,fontfamily=BB,fontsize=fs,color=col,va='center')
    ax.text(x+40,496,t1,fontfamily=B,fontweight='semibold',fontsize=20,color=NV,va='center')
    ax.text(x+40,526,t2,fontfamily=B,fontweight='semibold',fontsize=20,color=NV,va='center')
card(80,450,'OBRA Y EQUIPAMIENTO','US$ 0,6 A 1 M','estación mediana, 2 o 3 islas,','sin terreno (cálculo propio)',NV,fs=64)
card(570,450,'STOCK INICIAL','G. 390 MILL.','60.000 litros a G. 6.500,','parados antes de abrir',RD,fs=64)
card(1060,460,'LÍNEAS DE CRÉDITO','TOPEADAS','el capital de trabajo, el','problema que más se subestima',RD,fs=64)
rb(ax,80,586,1440,214,NV,10)
ax.text(120,636,'PARA UBICAR EL RANGO',fontfamily=BB,fontsize=32,color='#6DBB78',va='center')
for i,(t,d1,d2) in enumerate([('PETROPAR HERNANDARIAS','G. 3.870 MILL.','adjudicada en 2022 (DNCP)'),
                              ('BAHÍA COSTANERA NORTE','US$ 1 MILLÓN','estimado por la empresa, 2026'),
                              ('LO QUE PONE EL EMBLEMA','SE NEGOCIA','tanques, instalación, imagen')]):
    x=120+i*470
    ax.text(x,692,t,fontfamily=B,fontweight='bold',fontsize=21,color='white',va='center')
    ax.text(x,742,d1,fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
    ax.text(x,776,d2,fontfamily=B,fontweight='semibold',fontsize=17,color='#C9D4DF',va='center')
ax.text(80,856,'LA CLAVE',fontfamily=BB,fontsize=46,color=GR,va='center')
ax.text(270,856,'no es cuánto cuesta abrir, sino cuántos litros vas a vender al mes.',fontfamily=B,fontweight='semibold',fontsize=21,color=NV,va='center')
ax.add_patch(Rectangle((80,888),1440,1,color='#DCE3EA'))
ax.text(80,922,'Datos: cálculo de Energías LATAM, DNCP (licitación 410960), Estaciones Bahía y Víctor Yambay (Apesa) a Energías LATAM.',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('costo06-web.png',facecolor='white'); Image.open('costo06-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
