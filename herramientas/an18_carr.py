import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/an18/'; os.makedirs(O,exist_ok=True)
N=7
ID='2026-12-18-ande-codigo-rojo-tormenta-230-cuadrillas-sin-cortes-preventivos-intermitencias-estacion-de-servicio'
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









fig,ax=base(1,'ENERGÍA · PARAGUAY')
for i,(l,c_) in enumerate([('ANDE EN',W),('CÓDIGO ROJO:',W),('SIN CORTES',W),('PREVENTIVOS',G)]):
    ax.text(66,250+i*122,l,fontfamily=BB,fontsize=96,color=c_,va='center')
ax.add_patch(Rectangle((70,760),140,7,color=G))
for i,l in enumerate(['230 cuadrillas y un aviso: la red','puede volver a fallar']):
    ax.text(70,850+i*62,l,fontfamily=B,fontweight='bold',fontsize=38,color=W,va='center')
ax.text(70,1080,'Qué protege la estación de la luz que va y viene',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)
for k,(tag,t,items) in enumerate([
 ('LO QUE DIJO LA ANDE',['230','CUADRILLAS'],[('750 personas en todo el país','80 en Asunción y Central; apoyo de las FF. AA.'),('Sin desconexiones preventivas','Solo por seguridad en refugios, con la SEN'),('Código rojo con tres refuerzos','Amarillo +20, naranja +30, rojo +50 cuadrillas')]),
 ('EL ANTECEDENTE',['550.000','SIN LUZ EL 8/12'],[('80 % de la media tensión fuera de servicio','Reposición completa recién el lunes 14'),('Tres líneas de 220 kV y siete de 66 kV','Con descargas'),('"Pueden volver a generar intermitencias"','Félix Sosa, presidente de la ANDE')]),
 ('EL RIESGO',['LA LUZ QUE','VA Y VIENE'],[('Un corte limpio se maneja','Generador o playa cerrada'),('La intermitencia daña la electrónica','Surtidores, medición de tanques, POS, fiscal'),('Los picos al volver, también','Después de una falla en la red')]),
 ('ANTES DE ESTA NOCHE',['TRES','PROTECCIONES'],[('Contra sobretensiones en el tablero','Un electricista la instala en una tarde'),('UPS para caja, sistema y medición','Para apagar ordenado, no para vender'),('Transferencia del generador probada','Con carga, hoy')]),
 ('CUANDO VUELVE',['ENCENDER','DE A UNO'],[('Primero iluminación y oficina','Después surtidores, uno por uno'),('Al final compresores y heladeras','Verificar precio y totalizador'),('Cable caído = cable con tensión','Acordonar, no vender cerca, avisar a la ANDE')])]):
    fig,ax=base(k+2,tag)
    y=title(ax,t,size=92,step=108)
    cards(ax,items,y+50)
    save(fig,k+2)
fig,ax=base(7,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'¿Tu estación tiene protección contra sobretensiones?',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center',ha='center')
ax.text(540,990,'Enlace en este posteo',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,7)
print('ok')
