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
ID='2026-12-14-py08-cortada-jejui-desvio-py22-san-pablo-camiones-pesados-cisternas'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
ax.text(80,72,'RUTAS · SAN PEDRO',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'PY08 CORTADA: HAY DESVÍO, PERO NO PARA TODOS',fontfamily=BB,fontsize=58,color=NV,va='center')
ax.text(80,214,'El MOPC desvía por la PY03 y la PY22. En San Pablo, el puente del Jejuí restringe a los pesados.',fontfamily=B,fontsize=23,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
ax.text(80,292,'DESVÍO DEL MOPC HACIA EL NORTE',fontfamily=B,fontweight='bold',fontsize=20,color=MU,va='center')
pts=[('ASUNCIÓN','',NV),('SANTANÍ','PY03 a PY22',NV),('VILLA DEL\nROSARIO','PY22',NV),('SAN PABLO','Puente Jejuí:\npesados restringidos',RD),('YACARÉ ÑE\'Ẽ','Empalme PY11',NV),('GRAL. RESQUÍN','Destino',NV)]
y0=420; xs=[150+i*262 for i in range(6)]
ax.add_patch(Rectangle((xs[0],y0-3),xs[-1]-xs[0],6,color='#B8C4D0'))
for x,(n,d,c) in zip(xs,pts):
    ax.add_patch(plt.Circle((x,y0),20 if c==RD else 14,color=c,zorder=3))
    ax.text(x,y0-52,n,fontfamily=B,fontweight='bold',fontsize=19,color=c,ha='center',va='bottom',linespacing=1.0)
    if d: ax.text(x,y0+40,d,fontfamily=B,fontsize=17,color=c if c==RD else MU,ha='center',va='top',linespacing=1.1)
rb(ax,80,560,1440,90,'#FBE9EA',10)
ax.text(110,605,'PY08 cortada entre Liberación y General Resquín: el Jejuí se llevó el acceso norte del puente.',fontfamily=B,fontweight='semibold',fontsize=21,color=RD,va='center')
rb(ax,80,682,1440,128,NV,10)
for i,(k,d1) in enumerate([('CAMINERA','confirmá qué vehículos cruzan'),('ÚLTIMA DESCARGA','¿cuándo llegó y cuándo sale la próxima?'),('SIN FECHA','para reabrir la PY08')]):
    x=120+i*470
    ax.text(x,730,k,fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
    ax.text(x,776,d1,fontfamily=B,fontweight='semibold',fontsize=18,color='white',va='center')
ax.text(80,856,'No hay evidencia de faltantes por ahora. No recomendamos ruta para cisternas sin confirmación oficial.',fontfamily=B,fontweight='semibold',fontsize=20,color=NV,va='center')
ax.add_patch(Rectangle((80,888),1440,1,color='#DCE3EA'))
ax.text(80,922,'Desvío: MOPC (14/12/2026). La restricción en San Pablo no figura en el comunicado del MOPC. Esquema no a escala.',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('py14-web.png',facecolor='white'); Image.open('py14-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
