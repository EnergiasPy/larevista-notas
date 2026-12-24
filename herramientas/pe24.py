# Placa web · Perú, tanques y transporte por El Niño · 24/12/2026
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; NV='#0C1A29'; RD='#C0252D'; GR='#3A7D44'; MU='#4A5B6C'; SO='#F0F4F8'
def rb(ax,x,y,w,h,c,r=10): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
ID='2026-12-24-peru-tanques-kerosene-transporte-combustible-emergencia-el-nino-que-puede-copiar-paraguay'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D91023','#FFFFFF','#D91023')): ax.add_patch(Rectangle((i*1600/3,0),1600/3,18,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
NB='\u00a0'
ax.text(80,72,'REGIÓN · PERÚ · 24 DE DICIEMBRE DE 2026',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'EL PLAN DE PERÚ PARA QUE NO FALTE COMBUSTIBLE',fontfamily=BB,fontsize=66,color=NV,va='center')
ax.text(80,214,'El fenómeno El Niño cierra puertos y corta rutas. Estas son las cuatro medidas.',fontfamily=B,fontsize=22,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))
IT=[('18 NOV','EMERGENCIA PREVENTIVA','Por hasta ocho meses, en todo el país',0),
    ('4 DIC','SIN STOCK OBLIGATORIO','Para los mayoristas, hasta el 2 de enero',0),
    ('12 DIC','TANQUES SIN USO, HABILITADOS','En zonas de emergencia. Permiso de 60 días, con prueba de hermeticidad',1),
    ('23 DIC','ADUANA MÁS RÁPIDA','Para que las deudas en trámite no frenen la descarga',0)]
for k,(f,t,d,hl) in enumerate(IT):
    y=280+k*142
    rb(ax,80,y,1440,122,'#E6F2E7' if hl else SO,12); ax.add_patch(Rectangle((80,y),8,122,color=GR if hl else RD))
    ax.text(120,y+63,f,fontfamily=BB,fontsize=58,color=GR if hl else RD,va='center')
    ax.text(360,y+42,t,fontfamily=BB,fontsize=44,color=NV,va='center')
    ax.text(362,y+88,d,fontfamily=B,fontweight='semibold',fontsize=22,color=MU,va='center')
ax.add_patch(Rectangle((80,884),1440,1,color='#DCE3EA'))
ax.text(80,922,'Datos: Ministerio de Energía y Minas del Perú, Osinergmin y Decreto Supremo 307-2026-EF.',fontfamily=B,fontsize=18,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('pe24-web.png',facecolor='white'); Image.open('pe24-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
