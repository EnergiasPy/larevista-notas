import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/pu24/'; os.makedirs(O,exist_ok=True)
N=7
ID='2026-12-24-puertos-rio-paraguay-9-metros-que-pasa-con-el-combustible-terminales-villeta-san-antonio-pilar'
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
fig,ax=base(1,'CRECIDA DEL RÍO PARAGUAY')
for i,(l,c_) in enumerate([('EL RÍO, A',W),('11 CENTÍMETROS',W),('DE COMPLICAR',G),('A LOS PUERTOS',G)]): ax.text(66,245+i*142,l,fontfamily=BB,fontsize=122,color=c_,va='center')
ax.add_patch(Rectangle((70,780),140,7,color=G))
for i,l in enumerate(['¿Y el combustible? Qué se sabe','y qué tenés que hacer hoy']): ax.text(70,870+i*62,l,fontfamily=B,fontweight='bold',fontsize=38,color=W,va='center')
ax.text(70,1080,'Asunción: 8,89 metros el miércoles a las 17:30',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)
for k,(tag,t,items) in enumerate([
 ('LA MARCA',['POR QUÉ IMPORTAN','LOS 9 METROS'],[('El agua tapa los muelles','Algunos puertos quedarían restringidos'),('El río sube 10 a 15 cm por día','Puede pasar los 9 metros en estas horas'),('Pico: 9,50 a 9,70 metros','Del 26 de diciembre al 5 de enero')]),
 ('AL MIÉRCOLES 23',['CÓMO ESTÁN','LOS PUERTOS'],[('Asunción y Alberdi','El agua ya superó el muelle'),('Puertos privados','Operaban el miércoles, cerca de su límite'),('Pilar','Es la alternativa con más margen')]),
 ('EL COMBUSTIBLE',['QUÉ ESTÁ','EN JUEGO'],[('Buena parte entra por el río','A terminales de la ribera'),('8,8 millones de litros por día','Lo que vendió el mercado en noviembre'),('Por tierra, más difícil','20 de 45 pasos con Argentina, cerrados')]),
 ('SIN RESPUESTA OFICIAL',['LO QUE','FALTA SABER'],[('¿Para cuántos días hay stock?','De gasoil y de naftas'),('¿Qué terminales descargan?','Con el río a 9,50 metros'),('¿Hay plan alternativo?','Por ruta o desde otro puerto')]),
 ('PARA TU ESTACIÓN',['HACELO','HOY'],[('Llamá a tu distribuidora','De qué terminal sale y qué días entrega'),('Calculá tus días de stock','Litros en tanque / venta por día'),('Pedí lo justo para las fiestas','Si todos piden de más, falta'),('No se anunciaron cortes ni cupos','Que tu equipo lo sepa y lo diga')])]):
    fig,ax=base(k+2,tag); y=title(ax,t,size=92,step=108); cards(ax,items,y+50); save(fig,k+2)
fig,ax=base(7,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'¿Cuántos días de stock tenés?',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center',ha='center')
ax.text(540,990,'Link en la bio',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,7); print('ok')
