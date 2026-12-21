# Placa web 1600x1067 · Argentina · Ley bonaerense de aviso de precios · 19/12/2026
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; NV='#0C1A29'; RD='#C0252D'; GR='#3A7D44'; MU='#4A5B6C'; SO='#F0F4F8'
def rb(ax,x,y,w,h,c,r=10): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
ID='2026-12-21-rio-paraguay-8-50-metros-asuncion-record-1983-pronostico-9-50-estaciones-de-servicio'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
ax.text(80,72,'COMBUSTIBLES Y EESS · PARAGUAY',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'RÍO PARAGUAY: A MEDIO METRO DEL RÉCORD DE 1983',fontfamily=BB,fontsize=60,color=NV,va='center')
ax.text(80,214,'Siete puntos en nivel de desastre y una proyección oficial que pasó de 8,75 a 9,50 m en cuatro días.',fontfamily=B,fontsize=22,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
def blk(x,k,big,u,d1,d2):
    rb(ax,x,290,700,290,SO,10); ax.add_patch(Rectangle((x,290),8,290,color=RD))
    ax.text(x+44,340,k,fontfamily=B,fontweight='bold',fontsize=22,color=MU,va='center')
    ax.text(x+44,436,big,fontfamily=BB,fontsize=110,color=NV,va='center')
    ax.text(x+44+len(big)*50+20,452,u,fontfamily=B,fontweight='bold',fontsize=40,color=NV,va='center')
    ax.text(x+44,522,d1,fontfamily=B,fontweight='semibold',fontsize=22,color=NV,va='center')
    ax.text(x+44,552,d2,fontfamily=B,fontweight='semibold',fontsize=22,color=MU,va='center')
blk(80,'ASUNCIÓN, LUNES 21/12','8,50','m','El sábado: 8,07 m','Récord: 9,01 m (mayo de 1983)')
blk(820,'PICO PREVISTO (SEN)','9,50','m','Entre el 27 y el 30 de diciembre','Con 30 a 50 cm de margen hacia arriba')
rb(ax,80,616,1440,184,NV,10)
for i,(k,d1,d2) in enumerate([('7 PUNTOS','en nivel de desastre:','Concepción ya marca 9,30 m'),('160.000','personas afectadas,','unas 41.000 familias (SEN)'),('DESDE 9 METROS','algunos puertos quedarían','restringidos, según CAFyM')]):
    x=120+i*470
    ax.text(x,674,k,fontfamily=BB,fontsize=50,color='#6DBB78',va='center')
    ax.text(x,730,d1,fontfamily=B,fontweight='semibold',fontsize=20,color='white',va='center')
    ax.text(x,760,d2,fontfamily=B,fontweight='semibold',fontsize=20,color='white',va='center')
ax.text(80,856,'Si dependés de una terminal ribereña, hablá hoy con tu distribuidora por los pedidos de fin de año.',fontfamily=B,fontweight='semibold',fontsize=21,color=NV,va='center')
ax.add_patch(Rectangle((80,888),1440,1,color='#DCE3EA'))
ax.text(80,922,'Datos: DMH, ANNP y Secretaría de Emergencia Nacional (21/12/2026); CAFyM.',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('rp21-web.png',facecolor='white'); Image.open('rp21-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
