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
ID='2026-12-16-ueno-bank-consulta-bcp-a-que-banco-paso-mi-cuenta-transferencia-ahorristas'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
ax.text(80,72,'FINANZAS · PARAGUAY',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'UENO: YA PODÉS VER A QUÉ BANCO PASÓ TU CUENTA',fontfamily=BB,fontsize=58,color=NV,va='center')
ax.text(80,214,'El BCP habilitó la consulta en www.bcp.gov.py. Es la primera tanda: el resto se va sumando.',fontfamily=B,fontsize=23,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
ax.text(80,292,'CÓMO SIGUE EL PROCESO',fontfamily=B,fontweight='bold',fontsize=20,color=MU,va='center')
steps=[('LUN. 14/12','Primera transferencia','USD 213 M a 10 entidades',GR),('MAR. 15/12','Consulta en el BCP','A qué banco pasó tu cuenta',GR),('ESTA SEMANA','Segunda transferencia','Prevista para estos días',NV),('ANTES DEL FINDE','Tercer llamado','Adjudicación esperada',NV)]
y0=440
ax.add_patch(Rectangle((180,y0-3),1240,6,color='#B8C4D0'))
for i,(d,t,s2,c) in enumerate(steps):
    x=180+i*413
    ax.add_patch(plt.Circle((x,y0),20,color=c,zorder=3))
    ax.text(x,y0-52,d,fontfamily=B,fontweight='bold',fontsize=19,color=c,ha='center',va='bottom')
    ax.text(x,y0+48,t,fontfamily=B,fontweight='bold',fontsize=22,color=NV,ha='center',va='top')
    ax.text(x,y0+86,s2,fontfamily=B,fontsize=18,color=MU,ha='center',va='top')
rb(ax,80,632,1440,170,NV,10)
for i,(k,d1) in enumerate([('A LA VISTA','disponible de inmediato'),('CDA','nuevos, con los mismos plazos'),('PRÉSTAMOS','cuotas nov. y dic. al final, sin intereses')]):
    x=120+i*470
    ax.text(x,690,k,fontfamily=BB,fontsize=44,color='#6DBB78',va='center')
    ax.text(x,742,d1,fontfamily=B,fontweight='semibold',fontsize=18,color='white',va='center')
ax.text(80,850,'Nadie te va a pedir contraseñas, PIN ni códigos: si un mensaje te los pide, es una estafa.',fontfamily=B,fontweight='semibold',fontsize=20,color=RD,va='center')
ax.add_patch(Rectangle((80,888),1440,1,color='#DCE3EA'))
ax.text(80,922,'Datos: Banco Central del Paraguay (15/12/2026).',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('ue16-web.png',facecolor='white'); Image.open('ue16-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
