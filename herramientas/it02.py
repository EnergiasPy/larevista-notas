# Placa web · Decreto 7425: ISC 0 % del diésel hasta el 15/1 · 1/1/2027
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; NV='#0C1A29'; RD='#C0252D'; GR='#3A7D44'; MU='#4A5B6C'; SO='#F0F4F8'
def rb(ax,x,y,w,h,c,r=10): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
ID='2027-01-02-itaipu-arranca-2027-sin-tarifa-brasil-no-respondio-ande-factura-de-luz-estaciones'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
NB='\u00a0'
ax.text(80,72,'PARAGUAY · ENERGÍA · 2 DE ENERO DE 2027',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'ITAIPÚ ARRANCA 2027 SIN TARIFA',fontfamily=BB,fontsize=72,color=NV,va='center')
ax.text(80,214,'El entendimiento venció el 31 de diciembre. Brasil no respondió el pedido de prórroga.',fontfamily=B,fontsize=22,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
D=[('PARAGUAY PIDE','USD 19,28','Por kW-mes, un año más','Es la tarifa de 2024 a 2026','SIN RESPUESTA',GR),('BRASIL FIJÓ','USD 12,76','Por kW-mes, valor provisorio','Es 33,8 % menos','NO ES UN ACUERDO',RD),('LO QUE SIGUE','5 DE ENERO','Lula asume un nuevo mandato','Antes no se espera respuesta','PAGOS PROVISORIOS',NV)]
for k,(p,big,t1,t2,et,c) in enumerate(D):
    x=80+k*487; y=290
    rb(ax,x,y,466,540,SO,12); ax.add_patch(Rectangle((x,y),466,10,color=c))
    ax.text(x+36,y+80,p,fontfamily=BB,fontsize=54,color=NV,va='center')
    ax.text(x+36,y+210,big,fontfamily=BB,fontsize=58,color=c,va='center')
    ax.text(x+38,y+310,t1,fontfamily=B,fontweight='semibold',fontsize=21,color=NV,va='center')
    ax.text(x+38,y+352,t2,fontfamily=B,fontsize=21,color=MU,va='center')
    ax.text(x+36,y+470,et,fontfamily=BB,fontsize=36,color=MU,va='center')
ax.add_patch(Rectangle((80,884),1440,1,color='#DCE3EA'))
ax.text(80,922,'Datos: Ministerio de Industria y Comercio y Agencia Nacional de Energía Eléctrica de Brasil (ANEEL).',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('it02-web.png',facecolor='white'); Image.open('it02-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
