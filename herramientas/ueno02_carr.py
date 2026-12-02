import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/ueno02/'; os.makedirs(O,exist_ok=True)
N=7
ID='2026-12-02-petropar-ueno-convenio-55-millones-reintegros'
def rb(ax,x,y,w,h,c,r=14): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
def base(n, kicker):
    fig=plt.figure(figsize=(10.8,13.5),dpi=100,facecolor=BG); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1080); ax.set_ylim(1350,0); ax.axis('off')
    for i,c in enumerate(['#D52B1E','#FFFFFF','#0038A8']): ax.add_patch(Rectangle((0,i*7),1080,7,color=c))
    if kicker: ax.text(70,110,kicker,fontfamily=BC,fontweight='bold',fontsize=26,color=G,va='center')
    ax.text(1010,1295,'energiaslatam.com',fontfamily=BC,fontweight='bold',fontsize=28,color=W,va='center',ha='right')
    ax.text(70,1295,f'{n}/{N}',fontfamily=BC,fontweight='bold',fontsize=24,color=M,va='center')
    if n<N: ax.text(540,1295,'Deslizá  »',fontfamily=B,fontweight='semibold',fontsize=22,color=M,va='center',ha='center')
    return fig,ax
def title(ax,lines,y0=200,size=84,step=92,green_last=True):
    for i,l in enumerate(lines): ax.text(66,y0+i*step,l,fontfamily=BB,fontsize=size,color=G if (green_last and i==len(lines)-1) else W,va='center')
    return y0+len(lines)*step
def cards(ax,items,y0,h=140,gap=22):
    for k,(t,s) in enumerate(items):
        y=y0+k*(h+gap); rb(ax,60,y,960,h,CARD); ax.add_patch(Rectangle((60,y),10,h,color=G))
        ax.text(100,y+h*0.36,t,fontfamily=B,fontweight='bold',fontsize=31,color=W,va='center')
        ax.text(100,y+h*0.68,s,fontfamily=B,fontweight='semibold',fontsize=23,color=M,va='center')
def big3(ax,y,items,fs=62,col=None):
    for k,(big,t) in enumerate(items):
        yy=y+60+k*175; rb(ax,60,yy,960,150,CARD); ax.add_patch(Rectangle((60,yy),10,150,color=(col[k] if col else G)))
        ax.text(100,yy+60,big,fontfamily=BB,fontsize=fs,color=W,va='center')
        ax.text(102,yy+118,t,fontfamily=B,fontweight='semibold',fontsize=24,color=M,va='center')
def save(fig,k): fig.savefig(O+f'c{k}.png',facecolor=BG); Image.open(O+f'c{k}.png').convert('RGB').save(R+f'{ID}-c{k}.jpg',quality=92); plt.close(fig)

fig,ax=base(1,'LA ESTACIÓN DEL FUTURO · PARAGUAY')
for i,(l,c) in enumerate([('EL 40 %',W),('NO ERA',G),('GRATIS',G)]):
    ax.text(66,250+i*132,l,fontfamily=BB,fontsize=104,color=c,va='center')
ax.add_patch(Rectangle((70,700),140,7,color=G))
for i,l in enumerate(['Petropar debía mantener','USD 55 millones en ueno','para que el banco lo pagara']):
    ax.text(70,790+i*62,l,fontfamily=B,fontweight='bold',fontsize=40,color=W,va='center')
ax.text(70,1060,'El convenio del 31 de marzo, al descubierto',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)

fig,ax=base(2,'LO QUE EXIGÍA EL CONVENIO')
y=title(ax,['USD 55','MILLONES'],size=104,step=118)
cards(ax,[('USD 30 M en un CDA a 541 días','A plazo fijo, inmovilizados en el propio banco'),('USD 25 M de saldo promedio a la vista','En cuentas, disponibles pero comprometidos'),('Era condición obligatoria','Sin eso, el banco no financiaba los reintegros')],y+60)
save(fig,2)

fig,ax=base(3,'Y LO QUE NO ERA PLATA')
y=title(ax,['TAMBIÉN PEDÍA','ESTO'],size=88,step=104)
cards(ax,[('Promover los POS de Upay','En todas las estaciones de la red de la estatal'),('Ofrecer pólizas de seguros','Y recomendar migrar el pago de salarios al banco'),('Cajas de ahorro para operadores','La estatal las gestionaba para su propia red')],y+60)
save(fig,3)

fig,ax=base(4,'QUÉ DABA EL BANCO A CAMBIO')
y=title(ax,['EL 100 % DE','LOS REINTEGROS'],size=74,step=90)
cards(ax,[('Del 10 % al 40 % de vuelta','En estaciones Petropar con terminales Upay'),('Tope de G. 240.000 por mes','En el nivel más alto; G. 10.000 en el más bajo'),('Era el beneficio más fuerte del mercado','Ningún privado podía igualarlo')],y+60)
save(fig,4)

fig,ax=base(5,'CÓMO TERMINÓ')
y=title(ax,['USD 46 M','ADENTRO'],size=104,step=118)
cards(ax,[('El banco dejó de operar el 3 de noviembre','Ese día la estatal estimaba unos USD 24 millones'),('La cifra terminó en USD 46 millones','Por transferencias revertidas y cheques sin debitar'),('Cerca del 25 % del capital operativo','La condición del convenio terminó siendo la pérdida')],y+60)
save(fig,5)

fig,ax=base(6,'LA LECCIÓN PARA TU ESTACIÓN')
y=title(ax,['QUÉ PREGUNTAR','ANTES DE FIRMAR'],size=64,step=78)
cards(ax,[('¿Qué me pide a cambio?','Saldo mínimo, exclusividad de POS, cuenta sueldo, permanencia'),('¿Cuánta plata mía queda quieta?','Y en manos de quién: ese es el precio real del beneficio'),('¿Qué pasa si el otro se cae?','Si el contrato no lo dice, ese silencio es una respuesta')],y+50)
save(fig,6)

fig,ax=base(7,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'Le pedimos a Petropar el total devuelto, mes por mes',fontfamily=B,fontweight='semibold',fontsize=26,color=M,va='center',ha='center')
ax.text(540,990,'Enlace en este posteo',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,7)
print('ok')
