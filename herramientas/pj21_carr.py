import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/pj21/'; os.makedirs(O,exist_ok=True)
N=6
ID='2026-12-21-petropar-jet-a1-combustible-aviacion-cancela-laboratorio-licitacion-desierta'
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













fig,ax=base(1,'')
ph=Image.open('/home/claude/larevista-notas/img/2026-12-21-petropar-jet-a1-combustible-aviacion-cancela-laboratorio-licitacion-desierta-foto.jpg').convert('RGB')
w,h=ph.size; s=1080/w; ph=ph.resize((1080,int(h*s)))
ph=ph.crop((0,0,1080,min(640,ph.size[1])))
ax.imshow(ph,extent=(0,1080,14+ph.size[1],14),zorder=0)
ax.set_xlim(0,1080); ax.set_ylim(1350,0)
ax.text(1060,14+ph.size[1]-22,'Foto: Petropar',fontfamily=B,fontweight='semibold',fontsize=18,color=W,va='center',ha='right')
ax.text(70,705,'COMBUSTIBLES · PARAGUAY',fontfamily=BC,fontweight='bold',fontsize=26,color=G,va='center')
for i,(l,c_) in enumerate([('CINTA EN AGOSTO.',W),('HOY: NI COMBUSTIBLE',W),('NI LABORATORIO',G)]):
    ax.text(66,790+i*100,l,fontfamily=BB,fontsize=86,color=c_,va='center')
ax.text(70,1120,'Qué pasó con Petropar Aviación',fontfamily=B,fontweight='bold',fontsize=36,color=W,va='center')
save(fig,1)
for k,(tag,t,items) in enumerate([
 ('EL PRODUCTO',['COMPRA DE JET A-1','DESIERTA'],[('USD 22,8 millones, 16 lotes','Subasta internacional N.º 14/26'),('Una sola oferta, por 2 lotes','Silvio Pettirossi y Encarnación'),('Más del triple del referencial','USD 15,8 contra 5,1 millones')]),
 ('EL LABORATORIO',['SEIS EQUIPOS','CANCELADOS'],[('G. 3.297 millones','Para la planta de Villa Elisa'),('Para certificar el combustible','Estabilidad térmica, congelamiento...'),('Motivo: «extinción de la necesidad»','Según Control de Producto de Petropar')]),
 ('EL CONTEXTO',['CONTRATACIONES','EN PAUSA'],[('Circular interna del 8/11','Suspender lo no esencial'),('Desierta el 6/11','Resolución PR/WW N.º 1001/2026'),('En octubre: 12 prórrogas','Y el laboratorio sin comprar')]),
 ('QUÉ SIGNIFICA',['EL MERCADO','QUEDA COMO ESTÁ'],[('Sin producto ni certificación','Difícil abastecer aviones pronto'),('Proveedores actuales','Conservan el segmento'),('Entrar exige todo a la vez','Suministro, tanques, ASTM y logística')])]):
    fig,ax=base(k+2,tag)
    y=title(ax,t,size=92,step=108)
    cards(ax,items,y+50)
    save(fig,k+2)
fig,ax=base(6,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'¿Debería Petropar vender Jet A-1?',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center',ha='center')
ax.text(540,990,'Link en la bio',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,6)
print('ok')
