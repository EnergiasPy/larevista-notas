import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/vn23/'; os.makedirs(O,exist_ok=True)
N=7
ID='2026-12-23-ventas-combustibles-noviembre-2026-petropar-pierde-43-gasoil-igual-precio-ranking-emblemas-mic'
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
fig,ax=base(1,'YA ESTÁ NOVIEMBRE · DATOS DEL MIC')
for i,(l,c_) in enumerate([('A IGUAL',W),('PRECIO,',W),('PETROPAR',G),('PIERDE',G)]): ax.text(66,250+i*132,l,fontfamily=BB,fontsize=126,color=c_,va='center')
ax.add_patch(Rectangle((70,780),140,7,color=G))
for i,l in enumerate(['Vendió 43\u00a0% menos gasoil común','en noviembre que en octubre']): ax.text(70,870+i*62,l,fontfamily=B,fontweight='bold',fontsize=38,color=W,va='center')
ax.text(70,1080,'Ventas de combustibles · Paraguay',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)
for k,(tag,t,items) in enumerate([
 ('EL MES',['263 MILLONES','DE LITROS'],[('El mes más bajo de 2026','12,4 % menos que en octubre'),('Gasoil: −20,5 %','Es lo que más cayó'),('Naftas: −3,5 %','Aguantaron mucho mejor')]),
 ('RANKING POR EMBLEMA',['QUIÉN VENDIÓ','MÁS'],[('1. Petropar: 48,1 millones','−25,9 % contra octubre'),('2. Shell: 42,4 millones','−16,3 %'),('3. Petrobras: 28 millones','−11,6 %'),('4. Copetrol: 22,8 millones','−13,5 %'),('5. Puma: 18,8 millones','−0,6 %')]),
 ('LA BRECHA',['LA VENTAJA','SE ACHICÓ'],[('G. 705 por litro','Antes del 28 de octubre'),('G. 205 por litro','Desde el 28 de octubre'),('Cero contra Shell','Desde el 13 de noviembre')]),
 ('NO FUE SOLO EL PRECIO',['TAMBIÉN','PESÓ ESTO'],[('Se cortó el reintegro de ueno','Era de 40 % en Petropar'),('La época del año','En 2025 noviembre también cayó: casi 13 %'),('Petropar sigue primera','Y vende más que hace un año')]),
 ('PARA TU ESTACIÓN',['QUÉ HACER','CON ESTE DATO'],[('Compará tu gasoil','Si bajó menos de 21 %, te fue mejor'),('El cliente de precio se va rápido','Llegó por la brecha y se fue con ella'),('Ojo del 23 al 27','Petropar vuelve a abrir G. 500')])]):
    fig,ax=base(k+2,tag); y=title(ax,t,size=92,step=108)
    cards(ax,[(a.replace(' %','\u00a0%'),b.replace(' %','\u00a0%')) for a,b in items],y+50); save(fig,k+2)
fig,ax=base(7,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'¿A tu estación le fue mejor o peor?',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center',ha='center')
ax.text(540,990,'Link en la bio',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,7); print('ok')
