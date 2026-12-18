import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/br18/'; os.makedirs(O,exist_ok=True)
N=7
ID='2026-12-18-brasil-mato-grosso-do-sul-etanol-mas-barato-diesel-menos-que-paraguay-frontera-pedro-juan'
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









fig,ax=base(1,'REGIÓN · BRASIL')
for i,(l,c_) in enumerate([('FRONTERA:',W),('EL DIÉSEL',W),('BRASILEÑO SALE',W),('MENOS QUE EL NUESTRO',G)]):
    ax.text(66,250+i*122,l,fontfamily=BB,fontsize=90,color=c_,va='center')
ax.add_patch(Rectangle((70,760),140,7,color=G))
for i,l in enumerate(['Mato Grosso do Sul: etanol a R$ 4,18,','el más barato de Brasil']):
    ax.text(70,850+i*62,l,fontfamily=B,fontweight='bold',fontsize=38,color=W,va='center')
ax.text(70,1080,'Qué mira la estación de Pedro Juan y Salto del Guairá',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)
for k,(tag,t,items) in enumerate([
 ('EL ETANOL',['R$ 4,18','EL MÁS BARATO'],[('Mato Grosso do Sul, semana del 6 al 12/12','Media nacional R$ 4,37; Amapá R$ 5,76'),('Equivale a G. 4.620 por litro','13 % menos que el alcohol en Asunción (G. 5.290)'),('Paridad con la gasolina: 65 %','Al auto flex le conviene etanol')]),
 ('CAMPO GRANDE',['35 ESTACIONES','RELEVADAS'],[('Gasolina común: R$ 6,05 a 6,59','G. 6.680 a 7.280'),('Diésel S10: R$ 6,47 a 7,79','G. 7.150 a 8.600'),('Hasta 20,4 % entre estaciones','Del mismo barrio (Procon-MS)')]),
 ('CONTRA PARAGUAY',['EL DIÉSEL','QUEDA ABAJO'],[('Gasoil tipo III en Asunción','G. 8.685 (lista) a 9.490 (MIC)'),('S10 brasileño: G. 7.150 a 8.600','Un camión de 500 L ahorra G. 200.000 a 900.000'),('La nafta 93 quedó pareja','G. 7.190 contra G. 6.680 a 7.280')]),
 ('POR QUÉ',['SUBSIDIO','Y PRODUCTOR AL LADO'],[('Brasil paga un subsidio por litro de diésel','Prorrogado 30 días a comienzos de diciembre'),('Mato Grosso do Sul produce caña y etanol de maíz','El precio en el surtidor lo refleja'),('El real débil achica la ventaja paraguaya','5,68 por dólar')]),
 ('QUÉ MIRA LA ESTACIÓN',['EL DIÉSEL ES','EL PRODUCTO'],[('El transportista que cruza carga allá','Mientras dure el subsidio'),('La nafta 97 sigue a favor','G. 8.640 = R$ 7,82; casi no existe allá'),('Brecha de etanol: G. 670 por litro','Paraguay también produce')])]):
    fig,ax=base(k+2,tag)
    y=title(ax,t,size=88,step=104)
    cards(ax,items,y+50)
    save(fig,k+2)
fig,ax=base(7,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'¿Pasa lo mismo en tu frontera?',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center',ha='center')
ax.text(540,990,'Enlace en este posteo',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,7)
print('ok')
