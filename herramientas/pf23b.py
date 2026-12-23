# Placa web · empresas de energía más grandes de Sudamérica · 23/12/2026
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; NV='#0C1A29'; RD='#C0252D'; GR='#3A7D44'; MU='#4A5B6C'; SO='#F0F4F8'
def rb(ax,x,y,w,h,c,r=10): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
ID='2026-12-23-empresas-energia-mas-grandes-sudamerica-facturacion-2025-itaipu-petrobras-ypf-pdvsa'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
ax.text(80,66,'ENERGÍA · SUDAMÉRICA',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,134,'LA EMPRESA DE ENERGÍA MÁS GRANDE DE CADA PAÍS',fontfamily=BB,fontsize=62,color=NV,va='center')
ax.text(80,192,'Facturación 2025, en millones de dólares.',fontfamily=B,fontsize=22,color=MU,va='center')
ax.add_patch(Rectangle((80,216),80,5,color=RD))
import math
L=[('PETROBRAS','Brasil',89195),('ECOPETROL','Colombia',29533),('COPEC','Chile',21007),('YPF','Argentina',18448),('PDVSA','Venezuela',13700),('PETROECUADOR','Ecuador',11827),('EXXONMOBIL','Guyana',8143),('YPFB','Bolivia (2024)',4538),('LA PAMPILLA','Perú',4118),('ITAIPÚ','Paraguay',3017),('ANCAP','Uruguay',2191),('STAATSOLIE','Surinam',832)]
for i,(n,p,v) in enumerate(L):
    y=262+i*51; py=p=='Paraguay'
    if py: rb(ax,66,y-23,1468,46,'#E3F2E6',8)
    ax.text(80,y,n,fontfamily=BB,fontsize=33,color=GR if py else NV,va='center'); ax.text(330,y,p,fontfamily=B,fontweight='semibold',fontsize=19,color=MU,va='center')
    w=max(6,860*v/89195); rb(ax,520,y-12,w,24,GR if py else NV,3)
    ax.text(520+w+16,y+1,f'{v:,}'.replace(',','.'),fontfamily=BB,fontsize=34,color=GR if py else NV,va='center')
ax.add_patch(Rectangle((80,888),1440,1,color='#DCE3EA'))
ax.text(80,914,'Itaipú: total de la binacional, mitad de Paraguay. PDVSA: estimación. Petroecuador: monto mínimo. Copec: solo combustibles.',fontfamily=B,fontsize=17,color=MU,va='center')
ax.text(80,942,'Datos: balances e informes de las empresas y organismos oficiales. Elaboración de Energías LATAM.',fontfamily=B,fontsize=17,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('pf23b-web.png',facecolor='white'); Image.open('pf23b-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
