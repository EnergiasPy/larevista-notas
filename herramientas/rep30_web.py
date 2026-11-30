# Placa web 1600x1067 · Paraguay · Caacupe 70 horas sin cisternas · 30/11/2026
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; NV='#0C1A29'; RD='#C0252D'; GR='#3A7D44'; MU='#4A5B6C'; SO='#F0F4F8'
def rb(ax,x,y,w,h,c,r=10): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
ID='2026-11-30-represas-corpus-christi-itati-ita-cora-paraguay-argentina'; R='/home/claude/larevista-notas/img/'
fig=plt.figure(figsize=(16,10.67),dpi=100,facecolor='white'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(1067,0); ax.axis('off')
for i,c in enumerate(('#D52B1E','#FFFFFF','#0038A8')): ax.add_patch(Rectangle((0,i*6),1600,6,color=c))
ax.add_patch(Rectangle((0,0),1600,18,fill=False,ec='#DCE3EA',lw=1))
ax.text(80,72,'ENERGÍA · PARAGUAY Y ARGENTINA',fontfamily=B,fontweight='semibold',fontsize=20,color=GR,va='center')
ax.text(76,148,'DOS REPRESAS ENTRE PARAGUAY Y ARGENTINA',fontfamily=BB,fontsize=58,color=NV,va='center')
ax.text(80,214,'Hablaron los cancilleres, pero no se informó ningún documento firmado sobre las represas',fontfamily=B,fontsize=23,color=MU,va='center')
ax.add_patch(Rectangle((80,240),80,5,color=RD))

def card(x,w,k,big,t1,t2,col,fs=84):
    rb(ax,x,290,w,258,SO,10); ax.add_patch(Rectangle((x,290),8,258,color=col))
    ax.text(x+40,340,k,fontfamily=B,fontweight='bold',fontsize=20,color=MU,va='center')
    ax.text(x+40,422,big,fontfamily=BB,fontsize=fs,color=col,va='center')
    ax.text(x+40,496,t1,fontfamily=B,fontweight='semibold',fontsize=20,color=NV,va='center')
    ax.text(x+40,526,t2,fontfamily=B,fontweight='semibold',fontsize=20,color=NV,va='center')
card(80,450,'LO QUE SE ACORDÓ','2 PROYECTOS','Corpus Christi e Itatí–Itá','Corá, sobre el río Paraná',GR,fs=58)
card(570,450,'LA CIFRA ATRIBUIBLE','USD 5.000 M','para Corpus Christi, según','la COMIP y el IPPSE',GR,fs=58)
card(1060,460,'EL PLEBISCITO DE 1996','266.372','votos por el NO en Misiones,','contra 29.204 por el SÍ',RD,fs=64)

rb(ax,80,586,1440,214,NV,10)
ax.text(120,636,'QUÉ FALTA PARA QUE EXISTAN',fontfamily=BB,fontsize=32,color='#6DBB78',va='center')
for i,(t,d1,d2) in enumerate([('NADA FIRMADO','Lo que se firmó en la visita','fueron memorandos de gas'),
                              ('ITATÍ: 2.000 MW','De anteproyecto, según el INA;','sin potencia definitiva aprobada'),
                              ('CORPUS NECESITA UN PLEBISCITO','Lo exige el artículo 6 de la','Ley IV N° 56 de Misiones')]):
    x=120+i*470
    ax.text(x,692,t,fontfamily=B,fontweight='bold',fontsize=21,color='white',va='center')
    ax.text(x,738,d1,fontfamily=B,fontweight='semibold',fontsize=17,color='#C9D4DF',va='center')
    ax.text(x,768,d2,fontfamily=B,fontweight='semibold',fontsize=17,color='#C9D4DF',va='center')

ax.text(80,856,'NINGUNA TIENE OBRA INICIADA',fontfamily=BB,fontsize=46,color=GR,va='center')
ax.text(688,856,'y una represa de esta escala tarda de cinco a seis años en construirse.',fontfamily=B,fontweight='semibold',fontsize=21,color=NV,va='center')
ax.add_patch(Rectangle((80,888),1440,1,color='#DCE3EA'))
ax.text(80,922,'Datos: cancillerías de Paraguay y la Argentina, COMIP, IPPSE, INA, Resolución 420/96 del Tribunal Electoral de Misiones y Ley IV N° 56.',fontfamily=B,fontsize=17,color=MU,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
ax.text(80,1017,'LA ESTACIÓN',fontfamily=BB,fontsize=40,color='white',va='center'); ax.text(294,1017,'DEL FUTURO',fontfamily=BB,fontsize=40,color='#6DBB78',va='center')
ax.text(1520,1017,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=24,color='white',va='center',ha='right')
fig.savefig('rep30-web.png',facecolor='white'); Image.open('rep30-web.png').convert('RGB').save(R+ID+'-1.jpg',quality=88); plt.close(fig)
import os; print('ok',round(os.path.getsize(R+ID+'-1.jpg')/1024),'KB')
