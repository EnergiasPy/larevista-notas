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
ID='2026-12-17-tormentas-viernes-18-sabado-19-paraguay-dmh-que-preparar-estacion-de-servicio'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
ax.text(80,72,'CLIMA · PARAGUAY',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'VIENEN TORMENTAS: QUÉ PREPARAR EN LA ESTACIÓN',fontfamily=BB,fontsize=58,color=NV,va='center')
ax.text(80,214,'La DMH prevé lluvias fuertes y ráfagas desde la tarde del viernes 18 y durante el sábado 19.',fontfamily=B,fontsize=23,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
cards=[('VIERNES 18','Tarde y noche','Suroeste de la Región Oriental',NV),('SÁBADO 19','Todo el día','Se extiende al resto del país',NV),('50 A 100 MM','Lluvia acumulada','Puntualmente más',RD),('90 KM/H','Ráfagas de viento','Pueden superarse',RD)]
for i,(k,t1,t2,c) in enumerate(cards):
    x=80+i*365
    rb(ax,x,290,345,250,'#F2F5F8',12)
    ax.add_patch(Rectangle((x,290),345,8,color=c))
    ax.text(x+24,370,k,fontfamily=BB,fontsize=50,color=c,va='center')
    ax.text(x+24,440,t1,fontfamily=B,fontweight='bold',fontsize=21,color=NV,va='center')
    ax.text(x+24,480,t2,fontfamily=B,fontsize=18,color=MU,va='center')
ax.text(80,590,'ANTES DEL VIERNES A LA TARDE',fontfamily=B,fontweight='bold',fontsize=20,color=MU,va='center')
rb(ax,80,620,1440,190,NV,10)
items=[('GENERADOR','probado y con gasoil'),('STOCK','descarga antes, sin vaciar'),('TECHO Y CARTELES','chapas y banderas firmes'),('TAPAS HERMÉTICAS','que cierren bien; consultá a un especialista')]
for i,(k,d1) in enumerate(items):
    x=115+i*355
    ax.text(x,685,k,fontfamily=BB,fontsize=34,color='#6DBB78',va='center')
    ax.text(x,735,d1,fontfamily=B,fontweight='semibold',fontsize=17,color='white',va='center')
ax.text(80,860,'Después: medí agua en cada tanque y encendé por partes, con las bombas al final.',fontfamily=B,fontweight='semibold',fontsize=20,color=NV,va='center')
ax.add_patch(Rectangle((80,890),1440,1,color='#DCE3EA'))
ax.text(80,922,'Datos: DMH, reporte del 17/12/2026 (estimaciones iniciales, pueden cambiar).',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('tm17-web.png',facecolor='white'); Image.open('tm17-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
