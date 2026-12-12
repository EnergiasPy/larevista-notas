import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/et12/'; os.makedirs(O,exist_ok=True)
N=7
ID='2026-12-12-etanol-paraguay-corte-suprema-inpasa-cuota-50-cana-de-azucar-biocap'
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









fig,ax=base(1,'BIOCOMBUSTIBLES · PARAGUAY')
for i,(l,c_) in enumerate([('ETANOL: LA CUOTA',W),('DE CAÑA NO RIGE',W),('PARA INPASA',G)]):
    ax.text(66,250+i*132,l,fontfamily=BB,fontsize=104,color=c_,va='center')
ax.add_patch(Rectangle((70,700),140,7,color=G))
for i,l in enumerate(['La Corte hizo lugar a su acción','de inconstitucionalidad']):
    ax.text(70,790+i*62,l,fontfamily=B,fontweight='bold',fontsize=38,color=W,va='center')
ax.text(70,1060,'Lo informó BIOCAP. Qué cambia y qué no',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)
for k,(tag,t,items) in enumerate([
 ('EL FALLO',['QUÉ RESOLVIÓ','LA CORTE'],[('Acuerdo y Sentencia N.º 514','Del 9 de diciembre de 2026, según BIOCAP'),('Inaplicable respecto de INPASA','La exigencia de la Ley N.º 7357/2024'),('La sentencia aún no está publicada','Lo que se sabe sale del comunicado')]),
 ('LA NORMA',['QUÉ DICE','LA CUOTA'],[('Al menos 50 % de caña de azúcar','En el etanol comprado para la mezcla'),('Es sobre el origen del etanol','No sobre cuánto etanol lleva la nafta'),('Modificó la Ley N.º 5444/2015','En su artículo 7')]),
 ('LO QUE NO HACE',['NO DEROGA','LA CUOTA'],[('Vale para quien la promovió','Una sola empresa'),('Para el resto sigue vigente','Hasta que haya otra decisión'),('La mezcla en la nafta no cambia','El producto es el mismo')]),
 ('LOS NÚMEROS',['DE DÓNDE SALE','EL ETANOL'],[('686,87 millones de litros','Producidos de enero a octubre'),('84,7 % de cereales','15,3 % de caña de azúcar'),('422,30 millones al mercado interno','Sobre 642,30 millones vendidos')]),
 ('QUÉ SIGNIFICA PARA LA ESTACIÓN',['EN EL SURTIDOR','NO CAMBIA NADA'],[('El etanol lo compra la distribuidora','No la estación'),('Lo que hay que seguir es el costo','Por ahí llega cualquier efecto'),('Falta el texto de la sentencia','Para conocer su alcance exacto')])]):
    fig,ax=base(k+2,tag)
    y=title(ax,t,size=92,step=108)
    cards(ax,items,y+50)
    save(fig,k+2)
fig,ax=base(7,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'Compartila con otro operador',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center',ha='center')
ax.text(540,990,'Enlace en este posteo',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,7)
print('ok')
