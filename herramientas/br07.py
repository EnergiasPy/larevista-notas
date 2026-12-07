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
ID='2026-12-07-brasil-subsidio-diesel-vence-diciembre-estaciones-frontera'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#009C3B','#FFDF00','#002776')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
ax.text(80,72,'REGIÓN · BRASIL',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'BRASIL: EL SUBSIDIO AL DIÉSEL VENCE',fontfamily=BB,fontsize=70,color=NV,va='center')
ax.text(80,214,'Y cae la misma semana que el ISC en cero del gasoil en Paraguay.',fontfamily=B,fontsize=23,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
def card(x,w,k,big,t1,t2,col,fs=64):
    rb(ax,x,290,w,258,SO,10); ax.add_patch(Rectangle((x,290),8,258,color=col))
    ax.text(x+40,340,k,fontfamily=B,fontweight='bold',fontsize=20,color=MU,va='center')
    ax.text(x+40,422,big,fontfamily=BB,fontsize=fs,color=col,va='center')
    ax.text(x+40,496,t1,fontfamily=B,fontweight='semibold',fontsize=20,color=NV,va='center')
    ax.text(x+40,526,t2,fontfamily=B,fontweight='semibold',fontsize=20,color=NV,va='center')
card(80,450,'SUBVENCIÓN POR LITRO','R$ 2,12','prorrogada 30 días','desde el 27 de noviembre',RD)
card(570,450,'DIÉSEL S10 EN BOMBA','R$ 7,29','precio medio a mediados','de noviembre, según la ANP',NV)
card(1060,460,'EN PARAGUAY','G. 680','por litro de ISC al gasoil','vuelven el 1 de enero',RD)
rb(ax,80,586,1440,214,NV,10)
ax.text(120,636,'LOS TRES ESCENARIOS DE ENERO EN LA FRONTERA',fontfamily=BB,fontsize=32,color='#6DBB78',va='center')
for i,(t,d1,d2) in enumerate([('CAEN LOS DOS','SUBEN AMBAS','la brecha queda parecida'),('CAE SOLO PARAGUAY','CRUZAN A BRASIL','el diésel de allá queda más barato'),('CAE SOLO BRASIL','VENDE PARAGUAY','el que tenga stock gana')]):
    x=120+i*470
    ax.text(x,692,t,fontfamily=B,fontweight='bold',fontsize=21,color='white',va='center')
    ax.text(x,742,d1,fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
    ax.text(x,776,d2,fontfamily=B,fontweight='semibold',fontsize=17,color='#C9D4DF',va='center')
ax.text(80,856,'LA CLAVE',fontfamily=BB,fontsize=46,color=GR,va='center')
ax.text(270,856,'cerrá precio o volumen con tus flotas antes de Navidad.',fontfamily=B,fontweight='semibold',fontsize=21,color=NV,va='center')
ax.add_patch(Rectangle((80,888),1440,1,color='#DCE3EA'))
ax.text(80,922,'Datos: Ministerio de Hacienda y de Planificación de Brasil, ANP y Decreto N° 7298 (Paraguay). Escenarios: elaboración propia.',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('br07-web.png',facecolor='white'); Image.open('br07-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
