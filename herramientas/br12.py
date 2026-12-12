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
ID='2026-12-12-brasil-ley-complementaria-241-anp-notas-fiscales-postos-autorizacion'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#009C3B','#FFDF00','#002776')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
ax.text(80,72,'REGIÓN · BRASIL',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'BRASIL: SIN FACTURAS ABIERTAS, NO HAY AUTORIZACIÓN',fontfamily=BB,fontsize=56,color=NV,va='center')
ax.text(80,214,'La Ley Complementaria N.º 241 obliga a los puestos a darle acceso permanente a la ANP.',fontfamily=B,fontsize=23,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
ax.text(80,296,'LO QUE LA ANP VA A VER',fontfamily=B,fontweight='bold',fontsize=20,color=MU,va='center')
for i,(k,t1,t2) in enumerate([('NF-e','Factura electrónica','entre empresas'),('NFC-e','Factura electrónica','al consumidor'),('CT-e','Comprobante','de transporte')]):
    x=80+i*486
    rb(ax,x,322,468,150,SO,10); ax.add_patch(Rectangle((x,322),8,150,color=GR))
    ax.text(x+40,378,k,fontfamily=BB,fontsize=60,color=NV,va='center')
    ax.text(x+236,374,t1,fontfamily=B,fontweight='semibold',fontsize=17,color=NV,va='center')
    ax.text(x+236,400,t2,fontfamily=B,fontweight='semibold',fontsize=17,color=MU,va='center')
    ax.text(x+40,440,'acceso permanente',fontfamily=B,fontsize=17,color=MU,va='center')
ax.text(80,512,'EL CALENDARIO',fontfamily=B,fontweight='bold',fontsize=20,color=MU,va='center')
ev=[('8 DIC. 2026','Se publica la ley'),('17 ENE. 2027','Cierra la consulta de la ANP'),('27 ENE. 2027','Audiencia pública'),('JUN. 2027','Plazo para reglamentar')]
ax.add_patch(Rectangle((80,548),1440,4,color='#DCE3EA'))
for i,(d,t) in enumerate(ev):
    x=80+i*370
    ax.add_patch(plt.Circle((x+16,550),13,color=GR if i==0 else NV,zorder=5))
    ax.text(x,584,d,fontfamily=BB,fontsize=32,color=NV,va='center')
    ax.text(x,614,t,fontfamily=B,fontweight='semibold',fontsize=17,color=MU,va='center')
rb(ax,80,652,1440,148,NV,10)
for i,(k,d1,d2) in enumerate([('SIN ACCESO','no hay autorización nueva','ni se puede seguir operando'),('60 DÍAS','propone la ANP','para cumplir'),('SIN MULTAS','propias en la ley:','eso va al reglamento')]):
    x=120+i*470
    ax.text(x,698,k,fontfamily=BB,fontsize=44,color='#6DBB78',va='center')
    ax.text(x,744,d1,fontfamily=B,fontweight='semibold',fontsize=20,color='white',va='center')
    ax.text(x,772,d2,fontfamily=B,fontweight='semibold',fontsize=20,color='white',va='center')
ax.text(80,856,'La tendencia: fiscalizar la estación a distancia, con la factura electrónica como fuente.',fontfamily=B,fontweight='semibold',fontsize=21,color=NV,va='center')
ax.add_patch(Rectangle((80,888),1440,1,color='#DCE3EA'))
ax.text(80,922,'Datos: Diario Oficial de la Unión (Brasil) y Agencia Nacional del Petróleo (ANP).',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('br12-web.png',facecolor='white'); Image.open('br12-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
