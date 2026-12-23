# Placa web · catástrofe climática · 23/12/2026
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; NV='#0C1A29'; RD='#C0252D'; GR='#3A7D44'; MU='#4A5B6C'; SO='#F0F4F8'
def rb(ax,x,y,w,h,c,r=10): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
ID='2026-12-23-catastrofe-climatica-paraguay-decreto-7387-que-cambia-estaciones-de-servicio-120-dias-rio-paraguay'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
ax.text(80,72,'URGENTE · PARAGUAY',fontfamily=B,fontweight='semibold',fontsize=20,color=RD,va='center')
ax.text(76,148,'CATÁSTROFE CLIMÁTICA EN TODO EL PAÍS',fontfamily=BB,fontsize=74,color=NV,va='center')
ax.text(80,214,'Decreto 7387, del 23 de diciembre de 2026. Qué cambia y qué no para las estaciones de servicio.',fontfamily=B,fontsize=22,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
for k,(v,t1,t2) in enumerate([('120 DÍAS','de vigencia en todo el país,','con posibilidad de prórroga'),('8,82 M','marcó hoy el río en Asunción;','el récord de 1983 es 9,01 m'),('200.000','personas afectadas, según','la Secretaría de Emergencia')]):
    x=80+k*490; rb(ax,x,280,460,230,SO,10); ax.add_patch(Rectangle((x,280),8,230,color=RD))
    ax.text(x+36,350,v,fontfamily=BB,fontsize=74,color=NV,va='center'); ax.text(x+36,425,t1,fontfamily=B,fontsize=21,color=MU,va='center'); ax.text(x+36,460,t2,fontfamily=B,fontsize=21,color=MU,va='center')
for k,(h,c,L) in enumerate([('QUÉ HABILITA',GR,['Uso de las Fuerzas Armadas en la emergencia','Centro de comando único','Obras de defensa y despeje de caminos']),('QUÉ NO ES',RD,['No es un estado de excepción','No restringe derechos ni la circulación','No autoriza usar bienes privados'])]):
    x=80+k*735; ax.text(x,565,h,fontfamily=BB,fontsize=44,color=c,va='center')
    for m,l in enumerate(L):
        ax.add_patch(Rectangle((x,620+m*62),12,12,color=c)); ax.text(x+32,627+m*62,l,fontfamily=B,fontweight='semibold',fontsize=24,color=NV,va='center')
ax.add_patch(Rectangle((80,838),1440,1,color='#DCE3EA'))
ax.text(80,876,'Pico del río previsto entre el 26 de diciembre y el 5 de enero: de 9,50 a 9,70 m en Asunción.',fontfamily=B,fontweight='semibold',fontsize=23,color=NV,va='center')
ax.text(80,922,'Datos: Decreto 7387, Dirección de Meteorología e Hidrología y Secretaría de Emergencia Nacional.',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('cc23-web.png',facecolor='white'); Image.open('cc23-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
