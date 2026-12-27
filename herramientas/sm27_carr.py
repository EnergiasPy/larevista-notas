import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/sm27/'; os.makedirs(O,exist_ok=True)
N=6
ID='2026-12-27-termina-rebaja-petropar-500-vence-isc-diesel-31-diciembre-precios-semana'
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
fig,ax=base(1,'PRECIOS · PARAGUAY')
for i,(l,c_,z) in enumerate([('HOY TERMINA',G,140),('LA REBAJA',W,140),('DE PETROPAR',W,140)]): ax.text(66,[285,460,620][i],l,fontfamily=BB,fontsize=z,color=c_,va='center')
ax.add_patch(Rectangle((70,730),140,7,color=G))
for i,l in enumerate(['Y el jueves vence el impuesto','en cero del diésel']): ax.text(70,820+i*62,l,fontfamily=B,fontweight='bold',fontsize=38,color=W,va='center')
ax.text(70,1060,'Domingo 27 de diciembre de 2026',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)
for k,(tag,t,items) in enumerate([
 ('DESDE EL LUNES 28',['PETROPAR VUELVE','AL PRECIO ANTERIOR'],[('Diésel Porã: G. 8.685','Hasta hoy, G. 8.185'),('Kape 88: G. 6.690','Hasta hoy, G. 6.190'),('Oikoite 93: G. 7.190','Hasta hoy, G. 6.690'),('Aratiri 97: G. 8.690','Hasta hoy, G. 8.190')]),
 ('EL JUEVES 31',['VENCE EL ISC','0 % DEL DIÉSEL'],[('Rigió todo diciembre','Por decreto del Poder Ejecutivo'),('Pesa unos G. 680 por litro','Cálculo de Energías LATAM'),('No hay prórroga anunciada','Tampoco se confirmó que vuelva'),('1 de enero, feriado','Sin prórroga, el diésel ya paga impuesto')]),
 ('ADEMÁS',['LA LOGÍSTICA','SIGUE JUSTA'],[('Río Paraguay: 9,14 m en Asunción','El nivel más alto registrado, según la ANNP'),('Navegación suspendida en el Paraná','Bajo el puente Chaco–Corrientes'),('Sin demoras ni faltantes informados','Hasta esta mañana'),('No llegues justo al fin de semana largo','Revisá tu stock antes del miércoles')]),
 ('PARA TU ESTACIÓN',['QUÉ HACER','ESTA SEMANA'],[('Adheridos: cambiá precios el lunes','Y pedí cómo te compensan los G. 500'),('Petropar enfrente: la brecha se achica','Recuperá a los clientes que se fueron'),('Diésel: puede adelantarse la demanda','Hablá con tu distribuidora'),('Flotas: avisales las dos fechas','Les sirve para decidir cuándo cargar')])]):
    fig,ax=base(k+2,tag); y=title(ax,t,size=88,step=104); cards(ax,items,y+50); save(fig,k+2)
fig,ax=base(6,'')
ax.text(540,430,'LEÉ LA NOTA',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,540,'COMPLETA EN',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,660,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,730),220,6,color=G))
ax.text(540,820,'¿Vas a cargar diésel antes del 31?',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center',ha='center')
ax.text(540,990,'Link en la bio',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,6); print('ok')
