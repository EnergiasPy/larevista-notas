import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/costo06/'; os.makedirs(O,exist_ok=True)
N=7
ID='2026-12-06-cuanto-cuesta-abrir-estacion-servicio-paraguay-presupuesto'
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
for i,(l,c) in enumerate([('CUÁNTO CUESTA',W),('ABRIR UNA',W),('ESTACIÓN',G)]):
    ax.text(66,250+i*132,l,fontfamily=BB,fontsize=100,color=c,va='center')
ax.add_patch(Rectangle((70,700),140,7,color=G))
for i,l in enumerate(['La obra es solo la primera parte.','El presupuesto no termina','en el surtidor']):
    ax.text(70,790+i*62,l,fontfamily=B,fontweight='bold',fontsize=38,color=W,va='center')
ax.text(70,1060,'Los números, placa por placa',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)
fig,ax=base(2,'LA OBRA')
y=title(ax,['US$ 600.000','A 1 MILLÓN'],size=96,step=112)
cards(ax,[('Estación mediana, 2 o 3 islas de carga','Tanques enterrados, marquesina, tienda chica'),('Obra y equipamiento, sin terreno','Ni stock ni capital de trabajo'),('Es un cálculo de esta revista','Varía por tamaño, tanques, suelo y tienda')],y+50)
save(fig,2)
fig,ax=base(3,'DOS CASOS PÚBLICOS')
y=title(ax,['PARA UBICAR','EL RANGO'],size=90,step=108)
cards(ax,[('Petropar Hernandarias: G. 3.870 millones','Adjudicada en 2022, según la DNCP'),('Bahía Costanera Norte: US$ 1 millón','Estimación de la empresa, 2026'),('En los dos casos, sin terreno','El predio de Bahía lo cedió la Municipalidad')],y+50)
save(fig,3)
fig,ax=base(4,'LO QUE PUEDE PONER EL EMBLEMA')
y=title(ax,['NO TODO','LO PAGÁS VOS'],size=90,step=108)
cards(ax,[('Tanques o parte de la instalación','Es habitual, pero no hay regla fija'),('La imagen: marquesina, tótem, cartelería','Casi siempre la pone la bandera'),('A cambio de exclusividad y volumen','Leelo como financiación, no como regalo')],y+50)
save(fig,4)
fig,ax=base(5,'LO QUE NO ESTÁ EN EL PLANO')
y=title(ax,['G. 390','MILLONES'],size=100,step=116)
cards(ax,[('Stock inicial: 60.000 litros a G. 6.500','Plata parada en el tanque antes de abrir'),('Capital de trabajo para el giro','Líneas de crédito "todas topeadas", según Apesa'),('Terreno y habilitaciones','Ambiental, municipal y del MIC')],y+50)
save(fig,5)
fig,ax=base(6,'ANTES DE INVERTIR')
y=title(ax,['QUÉ','REVISAR'],size=96,step=112)
cards(ax,[('Obra separada de lo que pone el emblema','Para saber cuánto pagás vos'),('Stock y giro en el plan desde el día uno','Sin plata para el giro, no hay venta'),('El número que define: litros por mes','Con 7,2 % de margen, se recupera litro a litro')],y+50)
save(fig,6)
fig,ax=base(7,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'Con la cuenta completa de abrir una estación',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center',ha='center')
ax.text(540,990,'Enlace en este posteo',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,7)
print('ok')
