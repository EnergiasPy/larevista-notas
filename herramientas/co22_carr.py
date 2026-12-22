import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/co22/'; os.makedirs(O,exist_ok=True)
N=7
ID='2026-12-22-costanera-asuncion-cota-64-rio-paraguay-pronostico-9-95-record-1983'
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
for i,(l,c_) in enumerate([('COSTANERA:',W),('EL RÍO,',W),('AL RAS',W),('DEL BORDE',G)]):
    ax.text(66,250+i*122,l,fontfamily=BB,fontsize=110,color=c_,va='center')
ax.add_patch(Rectangle((70,760),140,7,color=G))
for i,l in enumerate(['Cota 64 contra el pronóstico.','Qué verificar en la estación']):
    ax.text(70,850+i*62,l,fontfamily=B,fontweight='bold',fontsize=38,color=W,va='center')
ax.text(70,1080,'DMH y proyectos de la Costanera · 22/12',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)
for k,(tag,t,items) in enumerate([
 ('LA COSTANERA',['COTA 64','≈ 9,90 METROS'],[('Cota 64 sobre el nivel del mar','Costanera Norte y Sur'),('En la escala del puerto: ≈ 9,90 m','Cero de la escala: 54,04 msnm'),('Récord de 1983: 9,01 m','Menos de un metro de margen')]),
 ('EL PRONÓSTICO',['9,95 METROS','EL 28/12'],[('Rango: de 9,57 a 10,83 m','DMH, emitido el 21/12'),('Hoy (21/12): 8,50 m','Subiría 1,45 m en una semana'),('El agua no espera al borde','Ya entra por desagües y bajos')]),
 ('1983',['9,01 METROS','29 DE MAYO'],[('Agua en el Puerto de Asunción','Llegó a la plazoleta de enfrente'),('Pilar: más de 10,05 m','90 % de la ciudad bajo agua'),('Nunca se repitió','1992: 8,55 m · 2019: 7,58 m')]),
 ('CERCA DEL RÍO',['VERIFICÁ','TU COTA'],[('Concepción 9,30 m (21/12)','Pronóstico 9,79 m'),('Alberdi 9,10 m (21/12)','Pronóstico 10,53 m'),('Pedí la cota de tu terreno','Al municipio o a tu agrimensor')]),
 ('EN LA ESTACIÓN',['REVISÁ','HOY'],[('Tanques casi vacíos','En zona que se inunda pueden flotar'),('Tapas, cámaras y agua de fondo','Medí todos los días'),('Tableros y stock','Cortá energía antes; pedidos de fin de año')])]):
    fig,ax=base(k+2,tag)
    y=title(ax,t,size=92,step=108)
    cards(ax,items,y+50)
    save(fig,k+2)
fig,ax=base(7,'')
ax.text(540,400,'SUBÍ EL RÍO',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,510,'EN EL INTERACTIVO',fontfamily=BB,fontsize=92,color=W,va='center',ha='center')
ax.text(540,640,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,710),220,6,color=G))
ax.text(540,800,'Compartilo con otro operador',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center',ha='center')
ax.text(540,990,'Link en la bio',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,7)
print('ok')
