# Placa web · ventas noviembre MIC · 23/12/2026
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; NV='#0C1A29'; RD='#C0252D'; GR='#3A7D44'; MU='#4A5B6C'; SO='#F0F4F8'
def rb(ax,x,y,w,h,c,r=10): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
ID='2026-12-23-ventas-combustibles-noviembre-2026-petropar-pierde-43-gasoil-igual-precio-ranking-emblemas-mic'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
NB='\u00a0'
ax.text(80,72,'YA ESTÁ NOVIEMBRE · DATOS DEL MIC · PARAGUAY',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'A IGUAL PRECIO, PETROPAR PIERDE',fontfamily=BB,fontsize=78,color=NV,va='center')
ax.text(80,214,'Ventas de combustibles en noviembre de 2026: 263,2 millones de litros, el mes más bajo del año.',fontfamily=B,fontsize=22,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
ax.text(80,300,'VENTAS POR EMBLEMA, EN MILLONES DE LITROS',fontfamily=B,fontweight='bold',fontsize=20,color=NV,va='center')
L=[('PETROPAR',48.1,64.9,'−25,9'),('SHELL',42.4,50.6,'−16,3'),('PETROBRAS',28.0,31.7,'−11,6'),('COPETROL',22.8,26.3,'−13,5'),('PUMA',18.8,18.9,'−0,6')]
for k,(n,v,o,p) in enumerate(L):
    y=360+k*100; c=RD if k==0 else NV
    ax.text(80,y,n,fontfamily=BB,fontsize=36,color=c,va='center')
    rb(ax,275,y-24,405*o/64.9,20,'#C9D4DF',3); rb(ax,275,y+2,405*v/64.9,26,c,3)
    ax.text(275+405*o/64.9+14,y-14,f'{o:.1f}'.replace('.',','),fontfamily=B,fontsize=18,color=MU,va='center')
    ax.text(275+405*v/64.9+14,y+16,f'{v:.1f}'.replace('.',','),fontfamily=B,fontweight='bold',fontsize=21,color=c,va='center')
    ax.text(890,y,p+NB+'%',fontfamily=BB,fontsize=38,color=c,va='center',ha='right')
rb(ax,250,850,24,14,'#C9D4DF',2); ax.text(284,858,'Octubre',fontfamily=B,fontsize=17,color=MU,va='center'); rb(ax,390,850,24,14,NV,2); ax.text(424,858,'Noviembre',fontfamily=B,fontsize=17,color=MU,va='center')
rb(ax,960,280,560,580,SO,12); ax.add_patch(Rectangle((960,280),8,580,color=RD))
ax.text(1000,325,'GASOIL COMÚN DE PETROPAR',fontfamily=B,fontweight='bold',fontsize=21,color=NV,va='center')
ax.text(1000,420,'−43'+NB+'%',fontfamily=BB,fontsize=130,color=RD,va='center')
ax.text(1000,505,'De 30,5 a 17,4 millones de litros.',fontfamily=B,fontweight='semibold',fontsize=21,color=NV,va='center')
ax.add_patch(Rectangle((1000,545),480,1,color='#C9D4DF'))
ax.text(1000,585,'SU VENTAJA DE PRECIO POR LITRO',fontfamily=B,fontweight='bold',fontsize=21,color=NV,va='center')
ax.text(1000,655,'G. 705',fontfamily=BB,fontsize=64,color=NV,va='center'); ax.text(1190,658,'antes del 28 de octubre',fontfamily=B,fontsize=20,color=MU,va='center')
ax.text(1000,735,'G. 205',fontfamily=BB,fontsize=64,color=NV,va='center'); ax.text(1190,738,'desde el 28 de octubre',fontfamily=B,fontsize=20,color=MU,va='center')
ax.text(1000,812,'CERO',fontfamily=BB,fontsize=64,color=RD,va='center'); ax.text(1190,815,'contra Shell, desde 13/11',fontfamily=B,fontsize=20,color=MU,va='center')
ax.add_patch(Rectangle((80,888),1440,1,color='#DCE3EA'))
ax.text(80,922,'Datos: Ministerio de Industria y Comercio (MIC). Gasoil común: tipo III. Precios de cartel con IVA incluido.',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('vn23-web.png',facecolor='white'); Image.open('vn23-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
