import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/ec30/'; os.makedirs(O,exist_ok=True)
N=6
ID='2026-12-30-ecuador-falta-gasolina-quito-estaciones-sin-combustible-refineria-esmeraldas-el-nino-paraguay'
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
fig,ax=base(1,'REGIÓN · ECUADOR')
for i,(l,c_,z) in enumerate([('ECUADOR:',W,104),('FALTA GASOLINA',G,128),('EN QUITO Y',W,104),('EL NORTE DEL PAÍS',W,92)]): ax.text(66,[250,385,520,650][i],l,fontfamily=BB,fontsize=z,color=c_,va='center')
ax.add_patch(Rectangle((70,750),140,7,color=G))
for i,l in enumerate(['Tercer día de filas en las estaciones.','Qué le enseña a la estación paraguaya.']): ax.text(70,840+i*62,l,fontfamily=B,fontweight='bold',fontsize=35,color=W,va='center')
ax.text(70,1060,'Miércoles 30 de diciembre de 2026',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)
for k,(tag,t,items) in enumerate([
 ('EN LA PLAYA',['QUÉ PASA EN','LAS ESTACIONES'],[('Falta la gasolina Extra','Es la de mayor venta en el país'),('Quito, Imbabura y Carchi','Las tres provincias más afectadas'),('Hasta 22 % menos de producto','En algunas estaciones, según el sector'),('Tope de 20 dólares por vehículo','Lo aplican estaciones de la capital')]),
 ('LAS CAUSAS',['TRES GOLPES','EN UN MES'],[('6 de diciembre: el poliducto','Perforación clandestina rumbo a Quito'),('Navidad: la refinería de Esmeraldas','Se inundó y paró por fuerza mayor'),('Las fiestas: 7 % a 8 % más demanda','Y más gente llenando el tanque'),('Ninguno solo vació las estaciones','La falta llegó por suma')]),
 ('LA RESPUESTA',['QUÉ DICE','EL GOBIERNO'],[('Tres días de Extra en la terminal','Y unos cuatro días de diésel'),('10 % más de Extra para el norte','Con horario ampliado de despacho'),('920.000 galones diarios de Extra','Unos 3,5 millones de litros'),('El precio no cambia','La Extra sigue a USD 0,81 por litro')]),
 ('PARAGUAY',['QUÉ MIRAR EN','TU ESTACIÓN'],[('Contá los eslabones al límite','Río, puerto, camión y demanda'),('Revisá tu contrato de suministro','Quién tiene prioridad si hay cupo'),('Contale al cliente tu stock','Baja la compra por miedo'),('Coordiná los turnos de carga','El camión también es stock')])]):
    fig,ax=base(k+2,tag); y=title(ax,t,size=88,step=104); cards(ax,items,y+50); save(fig,k+2)
fig,ax=base(6,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'¿Cuántos días de stock tiene tu estación?',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center',ha='center')
ax.text(540,990,'Link en la bio',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,6); print('ok')
