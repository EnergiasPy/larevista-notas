# Placa web · suspenden la navegación en el Paraná · 26/12/2026
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; NV='#0C1A29'; RD='#C0252D'; GR='#3A7D44'; MU='#4A5B6C'; SO='#F0F4F8'
def rb(ax,x,y,w,h,c,r=10): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
ID='2026-12-26-suspenden-navegacion-parana-puente-chaco-corrientes-combustible-paraguay-barcazas'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
NB='\u00a0'
ax.text(80,72,'URGENTE · RÍO PARANÁ · 26 DE DICIEMBRE DE 2026',fontfamily=B,fontweight='semibold',fontsize=20,color=RD,va='center')
ax.text(76,148,'SUSPENDEN LA NAVEGACIÓN BAJO EL PUENTE CHACO–CORRIENTES',fontfamily=BB,fontsize=51,color=NV,va='center')
ax.text(80,214,'Por ahí pasan los convoyes que traen combustible a Paraguay. No se informaron demoras.',fontfamily=B,fontsize=22,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
for j,(tt,col,items) in enumerate([('LO QUE SE SABE',GR,['La Prefectura argentina cerró el paso','Una barcaza chocó una defensa del puente','Unas 20 embarcaciones esperan','No hay hora de reapertura']),('LO QUE FALTA CONFIRMAR',RD,['Si hay convoyes con combustible en espera','Si algún embarque cambió su llegada','Cuánto va a durar el cierre','Qué stock tienen las terminales'])]):
    x=80+j*730; rb(ax,x,290,710,560,SO,12); ax.add_patch(Rectangle((x,290),8,560,color=col))
    ax.text(x+40,345,tt,fontfamily=BB,fontsize=50,color=col if j else NV,va='center')
    for k,t in enumerate(items):
        y=440+k*100; ax.add_patch(Rectangle((x+40,y-9),18,18,color=col)); ax.text(x+78,y,t,fontfamily=B,fontweight='semibold',fontsize=23,color=NV,va='center')
ax.add_patch(Rectangle((80,884),1440,1,color='#DCE3EA'))
ax.text(80,922,'Puente General Belgrano, sobre el río Paraná. Datos: Prefectura Naval Argentina.',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('pn26-web.png',facecolor='white'); Image.open('pn26-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
