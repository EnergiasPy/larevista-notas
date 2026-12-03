# Placa web 1600x1067 · Paraguay · Caacupe 70 horas sin cisternas · 30/11/2026
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; NV='#0C1A29'; RD='#C0252D'; GR='#3A7D44'; MU='#4A5B6C'; SO='#F0F4F8'
def rb(ax,x,y,w,h,c,r=10): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
ID='2026-12-03-isc-diesel-cero-decreto-7298-salto-enero'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
ax.text(80,72,'MERCADO Y PRECIOS · PARAGUAY',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'EL ISC DEL DIÉSEL ESTÁ EN CERO',fontfamily=BB,fontsize=70,color=NV,va='center')
ax.text(80,214,'Hasta el 31 de diciembre. El 1 de enero vuelve entero: unos G. 680 por litro.',fontfamily=B,fontsize=23,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))

def card(x,w,k,big,t1,t2,col,fs=84):
    rb(ax,x,290,w,258,SO,10); ax.add_patch(Rectangle((x,290),8,258,color=col))
    ax.text(x+40,340,k,fontfamily=B,fontweight='bold',fontsize=20,color=MU,va='center')
    ax.text(x+40,422,big,fontfamily=BB,fontsize=fs,color=col,va='center')
    ax.text(x+40,496,t1,fontfamily=B,fontweight='semibold',fontsize=20,color=NV,va='center')
    ax.text(x+40,526,t2,fontfamily=B,fontweight='semibold',fontsize=20,color=NV,va='center')
card(80,450,'LO QUE PAGA HOY EL GASOIL III','CERO','de ISC, por el Decreto 7298','del 1 de diciembre',GR,fs=72)
card(570,450,'LO QUE VOLVERÍA EL 1 DE ENERO','G. 680','por litro: la base plena de','G. 3.777,78 al 18 %',RD,fs=72)
card(1060,460,'SOLO ALCANZA A UN PRODUCTO','TIPO III','el gasoil más vendido. No toca','al tipo I ni a las naftas',RD,fs=72)

rb(ax,80,586,1440,214,NV,10)
ax.text(120,636,'CÓMO SE MOVIÓ EL IMPUESTO EN TRES SEMANAS',fontfamily=BB,fontsize=32,color='#6DBB78',va='center')
for i,(t,d1,d2) in enumerate([('HASTA EL 12/11','G. 680','por litro de ISC'),
                              ('DESDE EL 13/11','G. 340','la base, a la mitad'),
                              ('DESDE EL 1/12','CERO','no paga ISC'),
                              ('DESDE EL 1/1/2027','G. 680','si no se prorroga')]):
    x=120+i*352
    ax.text(x,692,t,fontfamily=B,fontweight='bold',fontsize=21,color='white',va='center')
    ax.text(x,742,d1,fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
    ax.text(x,776,d2,fontfamily=B,fontweight='semibold',fontsize=17,color='#C9D4DF',va='center')

ax.text(80,856,'EL STOCK DEL 31',fontfamily=BB,fontsize=46,color=GR,va='center')
ax.text(448,856,'es la decisión del mes: el tanque de esa noche se compró sin impuesto.',fontfamily=B,fontweight='semibold',fontsize=21,color=NV,va='center')
ax.add_patch(Rectangle((80,888),1440,1,color='#DCE3EA'))
ax.text(80,922,'Datos: Decreto N° 7298 del 1 de diciembre de 2026, Decreto N° 7229, y datos oficiales del régimen del ISC al gasoil.',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('dic01-web.png',facecolor='white'); Image.open('dic01-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
