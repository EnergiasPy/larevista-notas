import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/co29/'; os.makedirs(O,exist_ok=True)
N=6
ID='2026-12-29-colombia-gasolina-iva-19-por-ciento-1-enero-estaciones-venderan-menos-paraguay-isc'
def rb(ax,x,y,w,h,c,r=14): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
def base(n, kicker):
    fig=plt.figure(figsize=(10.8,13.5),dpi=100,facecolor=BG); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1080); ax.set_ylim(1350,0); ax.axis('off')
    for i,c in enumerate(['#FCD116','#003893','#CE1126']): ax.add_patch(Rectangle((0,i*7),1080,7,color=c))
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
fig,ax=base(1,'REGIÓN · COLOMBIA')
for i,(l,c_,z) in enumerate([('COLOMBIA:',W,104),('LA GASOLINA PAGA',W,104),('19 % DE IVA',G,128),('DESDE EL 1 DE ENERO',W,92)]): ax.text(66,[250,370,505,650][i],l,fontfamily=BB,fontsize=z,color=c_,va='center')
ax.add_patch(Rectangle((70,750),140,7,color=G))
for i,l in enumerate(['Las estaciones prevén vender menos.','Paraguay define su impuesto esta semana.']): ax.text(70,840+i*62,l,fontfamily=B,fontweight='bold',fontsize=35,color=W,va='center')
ax.text(70,1060,'Martes 29 de diciembre de 2026',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)
for k,(tag,t,items) in enumerate([
 ('QUÉ CAMBIA',['EL IVA PASA','DE 5 % A 19 %'],[('Solo en la gasolina corriente','El diésel conserva el 5 %'),('Ley 2646 de 2026','Sancionada el 24 de diciembre'),('También sube el impuesto al carbono','En la gasolina y en el diésel'),('La estación no es responsable del IVA','Pero le llega en el precio de compra')]),
 ('EL SURTIDOR',['CUÁNTO SUBE','LA GASOLINA'],[('Hoy: 15.886 pesos por galón','Unos USD 1,24 por litro'),('Enero: unos 18.100 pesos en Bogotá','Estimación de los gremios de estaciones'),('Son unos 1.650 pesos más por galón','Cerca de USD 0,13 por litro'),('El diésel subiría unos 630 pesos','Por el impuesto al carbono')]),
 ('LAS ESTACIONES',['POR QUÉ DICEN','QUE PIERDEN'],[('El margen es fijo por galón','No crece cuando sube el precio'),('80 millones de galones menos','Es la caída que proyectan para 2027'),('USD 28,6 millones menos al año','Lo que dejaría de recibir el sector'),('Reponer el stock cuesta más','Hace falta más capital de trabajo')]),
 ('PARAGUAY',['QUÉ MIRAR','ESTA SEMANA'],[('El ISC del diésel vence el jueves 31','Todavía sin prórroga anunciada'),('Si vuelve: unos G. 680 por litro','Cálculo de Energías LATAM'),('El margen no acompaña al precio','Y las comisiones de tarjeta suben solas'),('Hablá con tu distribuidora','Sobre plazos y stock antes del cambio')])]):
    fig,ax=base(k+2,tag); y=title(ax,t,size=88,step=104); cards(ax,items,y+50); save(fig,k+2)
fig,ax=base(6,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'¿Qué pasa con tus ventas cuando sube un impuesto?',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center',ha='center')
ax.text(540,990,'Link en la bio',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,6); print('ok')
