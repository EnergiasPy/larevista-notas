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
ID='2026-12-18-brasil-mato-grosso-do-sul-etanol-mas-barato-diesel-menos-que-paraguay-frontera-pedro-juan'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#009C3B','#FFDF00','#002776')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
ax.text(80,72,'REGIÓN · BRASIL',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'FRONTERA: LO QUE SE PAGA DEL LADO BRASILEÑO',fontfamily=BB,fontsize=58,color=NV,va='center')
ax.text(80,214,'Mato Grosso do Sul, semana del 6 al 12/12. En reales y convertido a guaraníes (BCP G. 6.278; R$ 5,68 por dólar).',fontfamily=B,fontsize=21,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
def blk(x,k,big,d1,d2,col):
    rb(ax,x,290,453,290,SO,10); ax.add_patch(Rectangle((x,290),8,290,color=col))
    ax.text(x+40,340,k,fontfamily=B,fontweight='bold',fontsize=21,color=MU,va='center')
    ax.text(x+40,436,big,fontfamily=BB,fontsize=66,color=NV,va='center')
    ax.text(x+40,522,d1,fontfamily=B,fontweight='semibold',fontsize=21,color=NV,va='center')
    ax.text(x+40,552,d2,fontfamily=B,fontweight='semibold',fontsize=21,color=MU,va='center')
blk(80,'ETANOL · MATO GROSSO DO SUL','R$ 4,18','= G. 4.620 por litro','El más barato de Brasil (ANP)',GR)
blk(573,'GASOLINA · CAMPO GRANDE','R$ 6,05-6,59','= G. 6.680 a 7.280','Procon-MS, 35 estaciones',GR)
blk(1066,'DIÉSEL S10 · CAMPO GRANDE','R$ 6,47-7,79','= G. 7.150 a 8.600','Hasta 20,4 % entre estaciones',RD)
rb(ax,80,616,1440,184,NV,10)
for i,(k,d1,d2) in enumerate([('PARAGUAY','Alcohol G. 5.290 · Nafta 93 G. 7.190','Gasoil III G. 8.685 a 9.490 (lista y MIC)'),('DIÉSEL','el S10 brasileño queda por','debajo del tipo III paraguayo'),('ETANOL','13 % más barato del lado','brasileño; la nafta, pareja')]):
    x=120+i*470
    ax.text(x,674,k,fontfamily=BB,fontsize=44,color='#6DBB78',va='center')
    ax.text(x,730,d1,fontfamily=B,fontweight='semibold',fontsize=20,color='white',va='center')
    ax.text(x,760,d2,fontfamily=B,fontweight='semibold',fontsize=20,color='white',va='center')
ax.text(80,856,'Para la estación de Pedro Juan, Capitán Bado o Salto del Guairá: el diésel es el producto a mirar; la nafta 97 sigue a favor.',fontfamily=B,fontweight='semibold',fontsize=20,color=NV,va='center')
ax.add_patch(Rectangle((80,888),1440,1,color='#DCE3EA'))
ax.text(80,922,'Datos: ANP (semana 6-12/12/2026), Procon-MS (8-10/12/2026), BCP y lista de precios sugeridos de Petrosur (2/12). Precios al público con impuestos.',fontfamily=B,fontsize=17,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('br18-web.png',facecolor='white'); Image.open('br18-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
