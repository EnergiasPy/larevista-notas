# Saludo de Navidad de APESA · 24/12/2026 · placa web + 4 placas de Instagram (correr desde /home/claude/chart)
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, textwrap
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; NV='#0C1A29'
ID='2026-12-24-mensaje-navidad-apesa-victor-yambay-estaciones-de-servicio-paraguay'; R='/home/claude/larevista-notas/img/'
L=Image.open('apesa24.png').convert('RGB')
def lienzo(w,h):
    fig=plt.figure(figsize=(w/100,h/100),dpi=100,facecolor=BG); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,w); ax.set_ylim(h,0); ax.axis('off')
    for i,c in enumerate(['#D52B1E','#FFFFFF','#0038A8']): ax.add_patch(Rectangle((0,i*7),w,7,color=c))
    return fig,ax
def logo(ax,x,y,w):
    h=w*L.height/L.width
    ax.add_patch(FancyBboxPatch((x-26,y-20),w+52,h+40,boxstyle='round,pad=0,rounding_size=18',color='white',lw=0))
    ax.imshow(L,extent=(x,x+w,y+h,y),aspect='auto',zorder=5,interpolation='lanczos')
def fin(fig,ax,w,h,p): ax.set_xlim(0,w); ax.set_ylim(h,0); fig.savefig('/tmp/t.png',facecolor=BG); Image.open('/tmp/t.png').convert('RGB').save(p,quality=92); plt.close(fig)
def pie(ax,n):
    ax.text(70,1295,f'{n}/4',fontfamily=BC,fontweight='bold',fontsize=24,color=M,va='center'); ax.text(1010,1295,'energiaslatam.com',fontfamily=BC,fontweight='bold',fontsize=28,color=W,va='center',ha='right')
    if n<4: ax.text(540,1295,'Deslizá  »',fontfamily=B,fontweight='semibold',fontsize=22,color=M,va='center',ha='center')
def parr(ax,t,y,n=50,fs=29,st=47):
    for l in textwrap.wrap(t,n): ax.text(70,y,l,fontfamily=B,fontsize=fs,color=W,va='center'); y+=st
    return y+26
# web
fig,ax=lienzo(1600,1067)
logo(ax,106,110,420)
ax.text(80,385,'MENSAJE DE NAVIDAD',fontfamily=BB,fontsize=120,color=W,va='center'); ax.text(80,528,'A LAS ESTACIONES DEL PAÍS',fontfamily=BB,fontsize=120,color=G,va='center')
ax.add_patch(Rectangle((82,610),140,7,color=G))
ax.text(80,690,'“Un gremio unido y fortalecido es nuestra mejor herramienta”',fontfamily=B,fontweight='semibold',fontsize=37,color=W,va='center')
ax.text(80,765,'Víctor Yambay, presidente de APESA',fontfamily=B,fontsize=28,color=M,va='center')
ax.add_patch(Rectangle((0,967),1600,100,color=NV))
t=ax.text(80,1018,'LA ESTACIÓN',fontfamily=BB,fontsize=44,color='white',va='center'); fig.canvas.draw(); x=t.get_window_extent().x1
ax.text(x+8,1018,'DEL FUTURO',fontfamily=BB,fontsize=44,color=G,va='center'); ax.text(1520,1018,'energiaslatam.com',fontfamily=B,fontweight='semibold',fontsize=25,color='white',va='center',ha='right')
fin(fig,ax,1600,1067,R+ID+'-1.jpg')
# 1
fig,ax=lienzo(1080,1350); logo(ax,96,130,500)
for i,(l,c) in enumerate([('FELIZ NAVIDAD,',W),('ESTACIONEROS',G)]): ax.text(66,540+i*165,l,fontfamily=BB,fontsize=150,color=c,va='center')
ax.add_patch(Rectangle((70,805),140,7,color=G))
for i,l in enumerate(['El mensaje de APESA a quienes','mueven las estaciones del país']): ax.text(70,890+i*60,l,fontfamily=B,fontweight='bold',fontsize=38,color=W,va='center')
ax.text(70,1080,'Víctor Yambay, presidente',fontfamily=B,fontweight='semibold',fontsize=28,color=M,va='center'); pie(ax,1); fin(fig,ax,1080,1350,R+'social/'+ID+'-c1.jpg')
# 2
fig,ax=lienzo(1080,1350); ax.text(66,130,'QUERIDOS COLEGAS, OPERADORES',fontfamily=BB,fontsize=68,color=W,va='center'); ax.text(66,212,'Y AMIGOS DEL SECTOR:',fontfamily=BB,fontsize=68,color=G,va='center')
y=parr(ax,'Al cerrar este año, hacemos una pausa necesaria para mirar atrás y valorar el camino recorrido. Ha sido un periodo complejo y desafiante para nuestro rubro; atravesamos momentos de fuerte volatilidad, ajustes operativos y una constante exigencia para sostener la rentabilidad y la calidad de nuestro servicio.',330)
y=parr(ax,'Sin embargo, si algo ha quedado demostrado una vez más es la resiliencia, el compromiso y la unidad de quienes estamos al frente de cada estación de servicio en todo el país. A pesar de las dificultades del mercado, nunca detuvimos el motor que mueve al Paraguay, manteniendo firme nuestro compromiso con nuestros colaboradores y con la ciudadanía.',y+10)
pie(ax,2); fin(fig,ax,1080,1350,R+'social/'+ID+'-c2.jpg')
# 3
fig,ax=lienzo(1080,1350)
y=parr(ax,'En esta Navidad, mi deseo es que cada uno de ustedes encuentre paz, descanso y el calor de sus familias. Que estas fiestas nos renueven las energías para encarar el próximo año con optimismo, sabiendo que un gremio unido y fortalecido es nuestra mejor herramienta para defender nuestro trabajo y construir un futuro más previsible para todos.',140)
ax.text(66,y+50,'¡MUY FELIZ NAVIDAD PARA USTEDES',fontfamily=BB,fontsize=64,color=G,va='center'); ax.text(66,y+132,'Y SUS SERES QUERIDOS!',fontfamily=BB,fontsize=64,color=G,va='center')
ax.text(70,y+230,'Un fraterno abrazo,',fontfamily=B,fontsize=30,color=W,va='center')
ax.text(70,y+305,'Víctor Yambay',fontfamily=B,fontweight='bold',fontsize=38,color=W,va='center'); ax.text(70,y+357,'Presidente de APESA',fontfamily=B,fontsize=28,color=M,va='center')
logo(ax,96,y+440,340); pie(ax,3); fin(fig,ax,1080,1350,R+'social/'+ID+'-c3.jpg')
# 4
fig,ax=lienzo(1080,1350)
ax.text(66,130,'Y DESDE LA ESTACIÓN',fontfamily=BB,fontsize=92,color=W,va='center'); ax.text(66,238,'DEL FUTURO, ¡GRACIAS!',fontfamily=BB,fontsize=92,color=G,va='center')
y=parr(ax,'Saludamos a todos los estacioneros, a los departamentos de ingeniería y de compras, y a todos los que, de una u otra forma, fueron parte de Energías Paraguay, de Energías LATAM y de la Expo de este año, que motivó esta revista.',370,46,32,52)
y=parr(ax,'Gracias a APESA, que nos acompaña con notas y con su palabra. Y a todo el sector del combustible y de la energía de Paraguay.',y+14,46,32,52)
ax.add_patch(Rectangle((70,y+20),140,7,color=G))
ax.text(66,y+110,'¡FELIZ NAVIDAD!',fontfamily=BB,fontsize=110,color=G,va='center')
pie(ax,4); fin(fig,ax,1080,1350,R+'social/'+ID+'-c4.jpg')
