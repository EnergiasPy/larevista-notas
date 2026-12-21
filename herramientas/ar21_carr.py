import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/ar21/'; os.makedirs(O,exist_ok=True)
N=10
ID='2026-12-21-avenida-artigas-obras-desvios-turno-manana-tarde-estaciones-de-servicio-cisternas'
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
for i,(l,c_) in enumerate([('AVENIDA ARTIGAS',W),('EN OBRAS:',W),('ASÍ SON',W),('LOS DESVÍOS',G)]):
    ax.text(66,250+i*122,l,fontfamily=BB,fontsize=96,color=c_,va='center')
ax.add_patch(Rectangle((70,760),140,7,color=G))
for i,l in enumerate(['Desde el lunes 21, a las 7:00.','Qué revisar en tu estación']):
    ax.text(70,850+i*62,l,fontfamily=B,fontweight='bold',fontsize=38,color=W,va='center')
ax.text(70,1080,'Plan de desvíos del MOPC · tramo 1',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)

from matplotlib.patches import Polygon, FancyArrowPatch
GRY='#3A4F6E'; YEL='#F2C230'; ROAD='#2A3F5F'
def road(ax,pts,w=26,c=ROAD,z=1):
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]; ax.plot(xs,ys,color=c,lw=w,solid_capstyle='round',zorder=z)
def route(ax,pts,c=RD,lw=7,ls='-'):
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]; ax.plot(xs,ys,color=c,lw=lw,ls=ls,zorder=5,solid_capstyle='round')
    for i in range(len(pts)-1):
        (x0,y0),(x1,y1)=pts[i],pts[i+1]; mx,my=(x0+x1)/2,(y0+y1)/2
        ax.add_patch(FancyArrowPatch((mx-(x1-x0)*0.04,my-(y1-y0)*0.04),(mx+(x1-x0)*0.04,my+(y1-y0)*0.04),arrowstyle='-|>',mutation_scale=34,color=c,zorder=6,lw=0))
def lbl(ax,x,y,t,rot=0,c=W,fs=22,ha='center'):
    ax.text(x,y,t,fontfamily=BC,fontweight='bold',fontsize=fs,color=c,rotation=rot,ha=ha,va='center',zorder=8)
def mapa(ax,tarde):
    rb(ax,60,300,960,700,'#132B4D',16)
    # calles
    road(ax,[(430,960),(430,400)])            # Teodoro Rojas
    road(ax,[(430,400),(860,400)])            # Juana Pabla Carrillo
    road(ax,[(200,960),(880,960)])            # Francisco Roa
    road(ax,[(880,960),(960,820),(860,330)])  # Santísimo Sacramento
    # Artigas: dos manos
    ax.add_patch(Rectangle((140,320),56,670,color='#2E8B57',zorder=2))   # ingreso
    ax.add_patch(Rectangle((200,320),56,640,color=YEL,zorder=2,hatch='//',ec='#7A5C00',lw=0))  # salida en obras
    for yy in (420,600,780): ax.add_patch(FancyArrowPatch((168,yy-40),(168,yy+40),arrowstyle='-|>',mutation_scale=30,color=W,zorder=4,lw=0))
    if not tarde:
        ax.plot([168,168],[330,985],color='#2E8B57',lw=0)  # placeholder
    else:
        ax.add_patch(Rectangle((140,320),28,670,color=YEL,zorder=3,hatch='//',ec='#7A5C00',lw=0))
    lbl(ax,228,650,'ZONA DE OBRAS',rot=90,c='#0C1A29',fs=22)
    lbl(ax,112,650,'AVDA. ARTIGAS',rot=90,fs=24)
    # ruta principal
    route(ax,[(228,975),(880,975),(965,825),(870,340)])
    # opcional
    route(ax,[(430,960),(430,415),(860,415)],c='#F08A8F',lw=5,ls=(0,(4,3)))
    lbl(ax,560,940,'GRAL. FRANCISCO ROA',fs=22)
    lbl(ax,455,680,'DR. TEODORO ROJAS',rot=90,fs=20,c=M)
    lbl(ax,645,375,'JUANA PABLA CARRILLO',fs=20,c=M)
    lbl(ax,955,560,'AVDA. SANTÍSIMO SACRAMENTO',rot=-78,fs=20)
    rb(ax,600,700,230,92,RD,10); lbl(ax,715,730,'DESVÍO PRINCIPAL',fs=22); lbl(ax,715,764,'por Francisco Roa',fs=19)
    rb(ax,500,470,240,92,'#7A2E33',10); lbl(ax,620,500,'DESVÍO OPCIONAL',fs=20,c='#F8C9CB'); lbl(ax,620,534,'Teodoro Rojas y Carrillo',fs=18,c='#F8C9CB')
    
    
def plano(n,tarde):
    fig,ax=base(n,'PLAN DE DESVÍO · MOPC')
    title(ax,['TURNO TARDE' if tarde else 'TURNO MAÑANA'],y0=200,size=92)
    mapa(ax,tarde)
    rb(ax,60,1030,960,190,CARD,12)
    ax.text(90,1075,'SALIDA DE ASUNCIÓN',fontfamily=BC,fontweight='bold',fontsize=24,color=RD,va='center')
    ax.text(90,1112,'Por Artigas hasta Gral. Francisco Roa y por Roa hacia Santísimo Sacramento.',fontfamily=B,fontweight='semibold',fontsize=19,color=W,va='center')
    ax.text(90,1160,'INGRESO A ASUNCIÓN',fontfamily=BC,fontweight='bold',fontsize=24,color=G,va='center')
    ax.text(90,1197,'Media calzada: se circula por un solo carril.' if tarde else 'Normal, sin cambios: los dos carriles.',fontfamily=B,fontweight='semibold',fontsize=19,color=W,va='center')
    ax.text(1010,1245,'Esquema propio con datos del MOPC. No está a escala.',fontfamily=B,fontsize=16,color=M,va='center',ha='right')
    save(fig,n)
plano(2,False); plano(3,True)
# placa 4: carriles
fig,ax=base(4,'TRAMO 1 · BOTÁNICO A SANTÍSIMA TRINIDAD')
title(ax,['MAÑANA Y TARDE:','ASÍ QUEDAN LOS CARRILES'],y0=200,size=80,step=88)
for j,(tt,tarde) in enumerate([('TURNO MAÑANA',False),('TURNO TARDE',True)]):
    x0=90+j*470
    rb(ax,x0,390,430,70,RD,10); lbl(ax,x0+215,425,tt,fs=30)
    ax.add_patch(Rectangle((x0+40,490),120,480,color='#2E8B57'))
    if tarde: ax.add_patch(Rectangle((x0+100,490),60,480,color=YEL,hatch='//',ec='#7A5C00',lw=0))
    else: ax.plot([x0+100,x0+100],[500,960],color=W,lw=3,ls=(0,(6,6)))
    for xx in ([x0+70] if tarde else [x0+70,x0+130]):
        for yy in (560,720,880): ax.add_patch(FancyArrowPatch((xx,yy-40),(xx,yy+40),arrowstyle='-|>',mutation_scale=30,color=W,lw=0))
    ax.add_patch(Rectangle((x0+180,490),110,400,color=YEL,hatch='//',ec='#7A5C00',lw=0))
    lbl(ax,x0+235,690,'ZONA DE OBRAS',rot=90,c='#0C1A29',fs=26)
    ax.plot([x0+235,x0+235,x0+410],[970,930,930],color=RD,lw=9,solid_capstyle='round')
    ax.add_patch(FancyArrowPatch((x0+380,930),(x0+425,930),arrowstyle='-|>',mutation_scale=40,color=RD,lw=0))
    lbl(ax,x0+330,900,'Gral. F. Roa',fs=18,c=M)
    lbl(ax,x0+100,470,'INGRESO',fs=18,c=G); lbl(ax,x0+235,470,'SALIDA',fs=18,c=M)
    ax.text(x0,1010,'Ingreso:',fontfamily=BC,fontweight='bold',fontsize=24,color=G,va='center')
    ax.text(x0,1048,'un carril' if tarde else 'normal, dos carriles',fontfamily=B,fontweight='semibold',fontsize=21,color=W,va='center')
    ax.text(x0,1092,'Salida:',fontfamily=BC,fontweight='bold',fontsize=24,color=RD,va='center')
    ax.text(x0,1130,'desvío por Francisco Roa',fontfamily=B,fontweight='semibold',fontsize=21,color=W,va='center')
ax.text(1010,1215,'Esquema propio con datos del MOPC.',fontfamily=B,fontsize=16,color=M,va='center',ha='right')
save(fig,4)

for k,(tag,t,items) in enumerate([
 ('EL TRAMO 1',['BOTÁNICO A','SANTÍSIMA TRINIDAD'],[('Desde el lunes 21, a las 7:00','Obras del MOPC'),('Se cierra la mano de salida','La que va hacia afuera de Asunción'),('Banderilleros y Policía de Tránsito','Asisten los desvíos')]),
 ('SALIDA DE ASUNCIÓN',['DESVÍO POR','FRANCISCO ROA'],[('Artigas hasta Gral. Francisco Roa','Y por Roa hacia Santísimo Sacramento'),('Opcional: Teodoro Rojas','Y Juana Pabla Carrillo'),('Igual en mañana y tarde','Todo el día')]),
 ('INGRESO A ASUNCIÓN',['MAÑANA NORMAL,','TARDE UN CARRIL'],[('Turno mañana: sin cambios','Ingreso normal por Artigas'),('Turno tarde: media calzada','Se circula por un solo carril'),('Seguí los cambios oficiales','El MOPC irá informando')]),
 ('LA OBRA',['USD 4 MILLONES','EN 6 KILÓMETROS'],[('Hormigón en cruces y recapado','Reposición de la carpeta asfáltica'),('ESSAP mueve las cañerías','Hacia las veredas'),('Unos 3 meses de obra','Financian MOPC e Itaipú')]),
 ('QUÉ HACER EN LA ESTACIÓN',['VERIFICÁ','TUS VOLÚMENES'],[('Medí tanques y días de stock','Que la cisterna no te encuentre al mínimo'),('Descargas en el turno mañana','Y confirmá por dónde entra la cisterna'),('Avisá a tus clientes','Por dónde se entra a la playa')])]):
    fig,ax=base(k+5,tag)
    y=title(ax,t,size=92,step=108)
    cards(ax,items,y+50)
    save(fig,k+5)
fig,ax=base(10,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'¿Tu estación está en la zona de obras?',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center',ha='center')
ax.text(540,990,'Link en la bio',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,10)
print('ok')
