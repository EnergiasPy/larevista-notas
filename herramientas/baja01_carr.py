import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/baja01/'; os.makedirs(O,exist_ok=True)
N=4
ID='2026-12-01-baja-diesel-petropar'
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

fig,ax=base(1,'ÚLTIMO MOMENTO · PARAGUAY')
for i,(l,c) in enumerate([('BAJA EL DIÉSEL',W),('G. 300',G),('POR LITRO',G)]):
    ax.text(66,290+i*140,l,fontfamily=BB,fontsize=100,color=c,va='center')
ax.add_patch(Rectangle((70,790),140,7,color=G))
for i,l in enumerate(['Petropar, desde hoy martes','Diésel Porã y Diésel Mbarete']):
    ax.text(70,890+i*62,l,fontfamily=B,fontweight='bold',fontsize=42,color=W,va='center')
ax.text(70,1070,'Para las naftas no se informaron cambios',fontfamily=B,fontweight='semibold',fontsize=28,color=M,va='center')
save(fig,1)

fig,ax=base(2,'CÓMO QUEDA LA PIZARRA DE PETROPAR')
y=title(ax,['LOS PRECIOS','DESDE HOY'],size=96,step=112)
cards(ax,[('Diésel Porã: G. 8.685','Venía de G. 8.985 por litro'),('Diésel Mbarete: G. 11.095','Venía de G. 11.395 por litro'),('Naftas sin cambios','Kape 88 G. 6.690 · Oikoite 93 G. 7.190 · Aratiri 97 G. 8.690')],y+60)
save(fig,2)

fig,ax=base(3,'LO QUE HAY QUE VER DETRÁS')
y=title(ax,['EL 31 AHORA','PESA MÁS'],size=96,step=112)
cards(ax,[('G. 600 menos desde el 13/11','Es lo que acumula el diésel de Petropar en tres semanas'),('Se apoya en el ISC reducido al 50 %','Y ese decreto vence el 31 de diciembre'),('Cuanto más baja hoy, más alto el escalón','Si no se prorroga, el 1 de enero hay que recuperar todo eso')],y+60)
save(fig,3)

fig,ax=base(4,'')
ax.text(540,360,'¿Y TU EMBLEMA',fontfamily=BB,fontsize=92,color=W,va='center',ha='center')
ax.text(540,460,'CUÁNDO ACOMPAÑA?',fontfamily=BB,fontsize=92,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,540),220,6,color=G))
for i,l in enumerate(['En noviembre la estatal movió primero','y los privados ajustaron después,','cada uno con su monto y su fecha.']):
    ax.text(540,640+i*54,l,fontfamily=B,fontweight='semibold',fontsize=32,color=M,va='center',ha='center')
ax.text(540,880,'Llamá hoy a tu distribuidora',fontfamily=B,fontweight='bold',fontsize=44,color=W,va='center',ha='center')
ax.text(540,1040,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=52,color=G,va='center',ha='center')
ax.text(540,1120,'Enlace en este posteo',fontfamily=B,fontweight='bold',fontsize=30,color=W,va='center',ha='center')
save(fig,4)
print('ok')
