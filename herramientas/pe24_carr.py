import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/pe24/'; os.makedirs(O,exist_ok=True)
N=7
ID='2026-12-24-peru-tanques-kerosene-transporte-combustible-emergencia-el-nino-que-puede-copiar-paraguay'
def rb(ax,x,y,w,h,c,r=14): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',color=c,lw=0))
def base(n, kicker):
    fig=plt.figure(figsize=(10.8,13.5),dpi=100,facecolor=BG); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1080); ax.set_ylim(1350,0); ax.axis('off')
    for i,c in enumerate(['#D91023','#FFFFFF','#D91023']): ax.add_patch(Rectangle((i*360,0),360,21,color=c))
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
fig,ax=base(1,'REGIÓN · PERÚ')
for i,(l,c_) in enumerate([('SI EL AGUA',W),('CORTA TODO,',W),('¿CÓMO LLEGA EL',G),('COMBUSTIBLE?',G)]): ax.text(66,225+i*152,l,fontfamily=BB,fontsize=122,color=c_,va='center')
ax.add_patch(Rectangle((70,780),140,7,color=G))
for i,l in enumerate(['Perú ya habilitó tanques sin uso.','Qué puede copiar Paraguay']): ax.text(70,870+i*62,l,fontfamily=B,fontweight='bold',fontsize=38,color=W,va='center')
ax.text(70,1080,'El río Paraguay marcó 8,93 metros hoy en Asunción',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)
for k,(tag,t,items) in enumerate([
 ('LA LÍNEA DE TIEMPO',['CUATRO MEDIDAS','EN CINCO SEMANAS'],[('18 de noviembre: emergencia','Preventiva, por hasta ocho meses'),('4 de diciembre: stock','Mayoristas sin reserva obligatoria por 30 días'),('12 de diciembre: tanques y transporte','Permisos de 60 días en zonas de emergencia'),('23 de diciembre: aduana','Las deudas en trámite no frenan la descarga')]),
 ('LAS ESTACIONES',['TANQUES SIN USO,','CON CONDICIONES'],[('Avisar antes','Qué tanque y qué producto'),('Limpieza y hermeticidad','Comprobadas antes de cargar'),('Cañerías y surtidores','Compatibles y en funcionamiento'),('¿Parado más de tres años?','Prueba de hermeticidad registrada')]),
 ('EL TRANSPORTE',['LLEVAR COMBUSTIBLE','EN CONTENEDORES'],[('Hasta 3.785 litros por vehículo','Son 1.000 galones'),('Sin el registro habitual','Con declaración jurada y seguro vigente'),('Respuesta en un día hábil','Es el plazo máximo del regulador')]),
 ('PARA PARAGUAY',['CUATRO IDEAS','PARA COPIAR'],[('Reglas antes del faltante','No cuando ya no hay producto'),('Días de stock por planta','Acá no encontramos una cifra pública'),('Permisos cortos y rápidos','Con papeles y con control'),('Usar la capacidad que ya existe','Tanques parados en zona alta')]),
 ('OJO, ESTACIONERO',['EN PARAGUAY','NO ESTÁ HABILITADO'],[('No reactives tanques por tu cuenta','Ni lleves combustible sin autorización'),('Lo que sí podés hacer hoy','Listar los tanques que tenés parados'),('Buscá la última prueba','De hermeticidad de cada uno'),('Revisá tu seguro','Y si cubre esos tanques')])]):
    fig,ax=base(k+2,tag); y=title(ax,t,size=92,step=108); cards(ax,items,y+50); save(fig,k+2)
fig,ax=base(7,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'¿Tenés tanques sin uso?',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center',ha='center')
ax.text(540,990,'Link en la bio',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,7); print('ok')
