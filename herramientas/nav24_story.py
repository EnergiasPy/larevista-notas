# Historia de saludo de Nochebuena y Navidad · 24/12/2026 (correr desde /home/claude/chart)
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, textwrap
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, Polygon, Circle
from PIL import Image
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; Y='#F2C94C'
fig=plt.figure(figsize=(10.8,19.2),dpi=100,facecolor=BG); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1080); ax.set_ylim(1920,0); ax.axis('off')
for i,c in enumerate(['#D52B1E','#FFFFFF','#0038A8']): ax.add_patch(Rectangle((0,i*9),1080,9,color=c))
t=ax.text(540,300,'LA ESTACIÓN ',fontfamily=BB,fontsize=58,color=W,va='center',ha='right'); ax.text(540,300,'DEL FUTURO',fontfamily=BB,fontsize=58,color=G,va='center',ha='left')
# arbolito
cx=540
for k,(y0,h,w) in enumerate([(400,150,150),(480,180,220),(580,210,300)]): ax.add_patch(Polygon([(cx,y0),(cx-w/2,y0+h),(cx+w/2,y0+h)],closed=True,color='#3A7D44' if k%2==0 else '#46935A',lw=0))
ax.add_patch(Rectangle((cx-22,790),44,50,color='#7A5230'))
import math
ax.add_patch(Polygon([(cx+34*(1 if j%2==0 else .42)*math.sin(j*math.pi/5),392-34*(1 if j%2==0 else .42)*math.cos(j*math.pi/5)) for j in range(10)],closed=True,color=Y,lw=0))
for x,y,c in [(505,520,Y),(580,600,'#E5484D'),(470,650,'#E5484D'),(560,700,Y),(620,740,W),(450,750,W),(520,760,'#E5484D')]: ax.add_patch(Circle((x,y),10,color=c))
ax.text(540,950,'FELIZ NOCHEBUENA',fontfamily=BB,fontsize=118,color=W,va='center',ha='center')
ax.text(540,1080,'Y FELIZ NAVIDAD',fontfamily=BB,fontsize=118,color=G,va='center',ha='center')
ax.add_patch(Rectangle((470,1165),140,7,color=G))
y=1260
for l in ['A todos los estacioneros y a todo','el sector del combustible y de la','energía de Paraguay: gracias por','acompañarnos este año.']: ax.text(540,y,l,fontfamily=B,fontweight='semibold',fontsize=40,color=W,va='center',ha='center'); y+=58
y+=30
for l in ['Un abrazo especial para quienes pasan','esta noche de turno en la estación y para','las familias afectadas por la crecida.']: ax.text(540,y,l,fontfamily=B,fontsize=32,color=M,va='center',ha='center'); y+=48
ax.text(540,1730,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=34,color=W,va='center',ha='center')
fig.savefig('/tmp/nav.png',facecolor=BG); Image.open('/tmp/nav.png').convert('RGB').save('/home/claude/larevista-notas/img/social/2026-12-24-saludo-nochebuena-navidad-story.jpg',quality=92); print('ok')
