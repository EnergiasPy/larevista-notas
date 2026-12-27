# Placa web · reglas para cruzar el puente Chaco–Corrientes · 27/12/2026
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; NV='#0C1A29'; RD='#C0252D'; GR='#3A7D44'; MU='#4A5B6C'; SO='#F0F4F8'
def rb(ax,x,y,w,h,c,r=10): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
ID='2026-12-27-puente-chaco-corrientes-reglas-convoyes-180-metros-combustible-paraguay-hidrovia'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
NB='\u00a0'
ax.text(80,72,'HIDROVÍA · RÍO PARANÁ · 27 DE DICIEMBRE DE 2026',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'LAS REGLAS PARA CRUZAR EL PUENTE CHACO–CORRIENTES',fontfamily=BB,fontsize=58,color=NV,va='center')
ax.text(80,214,'Por ahí pasan los convoyes que suben a Paraguay. Hoy el paso está cerrado y sin fecha.',fontfamily=B,fontsize=22,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
C=[('180 × 50 METROS','Tamaño máximo del convoy. Antes, 230 de largo',NV),('9,50 METROS','Altura máxima del Paraná para cruzar',NV),('20 KM/H','Ráfagas de viento, como máximo',NV),('10 KM/H','La corriente tiene que ser menor',NV),('CERRADO','Hasta terminar la revisión técnica del puente',RD),('2 CHOQUES','En el mismo pilote, en menos de tres meses',RD)]
for k,(big,t,c) in enumerate(C):
    x=80+(k%2)*730; y=290+(k//2)*190
    rb(ax,x,y,710,165,SO,12); ax.add_patch(Rectangle((x,y),8,165,color=RD if c==RD else GR))
    ax.text(x+40,y+62,big,fontfamily=BB,fontsize=62,color=c,va='center')
    ax.text(x+42,y+125,t,fontfamily=B,fontsize=23,color=MU,va='center')
ax.add_patch(Rectangle((80,884),1440,1,color='#DCE3EA'))
ax.text(80,922,'Puente General Belgrano. Datos: Prefectura Naval Argentina. No se informaron demoras de combustible.',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('rg27-web.png',facecolor='white'); Image.open('rg27-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
