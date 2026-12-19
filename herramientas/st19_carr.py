import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/st19/'; os.makedirs(O,exist_ok=True)
N=8
ID='2026-12-19-tormenta-ande-repuso-85-por-ciento-red-dmh-142-mm-aeropuerto-estaciones-de-servicio'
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











fig,ax=base(1,'COMBUSTIBLES Y EESS · PARAGUAY')
for i,(l,c_) in enumerate([('TORMENTA:',W),('CAYERON 142,9',W),('MILÍMETROS Y',W),('83.000 SIN LUZ',G)]):
    ax.text(66,250+i*122,l,fontfamily=BB,fontsize=96,color=c_,va='center')
ax.add_patch(Rectangle((70,760),140,7,color=G))
for i,l in enumerate(['La ANDE ya repuso el 85 % de la red.','Qué revisar en la estación']):
    ax.text(70,850+i*62,l,fontfamily=B,fontweight='bold',fontsize=38,color=W,va='center')
ax.text(70,1080,'Datos oficiales de la DMH y la ANDE · 19/12',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)
for k,(tag,t,items) in enumerate([
 ('CUÁNTO LLOVIÓ (DMH, 18 Y 19/12)',['NUEVE ESTACIONES','PASARON LOS 100'],[('Concepción: 158,3 mm','El más alto del país'),('Aeropuerto Silvio Pettirossi: 142,9 mm','El más alto de Central'),('San Pedro 142,7 · Ñeembucú 137,4','Misiones 136,3 · Pdte. Hayes 106,8')]),
 ('EL CORTE',['68 DE 312','ALIMENTADORES'],[('Red de 23 kV del área metropolitana','Fuera de servicio la noche del viernes'),('Unas 83.000 familias sin luz','En el pico del corte'),('100 cuadrillas trabajando','También en reclamos de baja tensión')]),
 ('LA REPOSICIÓN',['85 % A LAS','13:45'],[('11:00: 55 alimentadores normalizados','Y 13 en verificación'),('13:45: 85 % de la red primaria','Unos 8.000 clientes todavía sin luz'),('Asunción y 8 ciudades de Central','Luque, Ñemby, San Lorenzo, Villa Elisa…')]),
 ('POR QUÉ SE CORTÓ',['RED DEBILITADA','DESDE EL 8/12'],[('Puentes y líneas que se soltaron','Media y baja tensión, por el calor'),('Cortocircuitos por averías simultáneas','No fueron sobre todo árboles caídos'),('Puede haber cortes nuevos','El 8/12 hubo 550.000 clientes sin luz')]),
 ('EL RÍO PARAGUAY (ANNP Y DMH)',['8,07 METROS','EN ASUNCIÓN'],[('Subió 37 cm en 24 horas','Nivel de desastre en el puerto de Asunción'),('DMH: 8,75 m para Navidad','ANNP: unos 9 m hacia el 30/12; récord, 9,01 m (1983)'),('Desde 9 m, puertos restringidos','Hoy Villeta, San Antonio y Pilar operan normal')]),
 ('QUÉ REVISAR EN LA ESTACIÓN',['GENERADOR','Y TANQUES'],[('Generador: combustible, batería, prueba','Y qué equipos alimenta'),('Al volver la luz, encender por partes','Surtidores, controladores y posnet'),('Medir agua de fondo con pasta','Sobre todo si hubo agua en la playa')])]):
    fig,ax=base(k+2,tag)
    y=title(ax,t,size=92,step=108)
    cards(ax,items,y+50)
    save(fig,k+2)
fig,ax=base(8,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'¿Tu estación tiene generador listo?',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center',ha='center')
ax.text(540,990,'Link en la bio',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,8)
print('ok')
