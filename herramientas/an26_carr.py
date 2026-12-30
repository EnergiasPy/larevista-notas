import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image
import os
plt.rcParams['text.parse_math']=False
for f in ['BebasNeue-Regular.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','BarlowCondensed-Bold.ttf']: fm.fontManager.addfont(f)
BB='Bebas Neue'; B='Barlow'; BC='Barlow Condensed'; BG='#0F213D'; W='#F4F6F9'; M='#9FB3C8'; G='#76C46E'; CARD='#17305A'; RD='#E2484F'
R='/home/claude/larevista-notas/img/social/'; O='/home/claude/out/an26/'; os.makedirs(O,exist_ok=True)
N=10
ID='2026-12-31-el-2026-en-numeros-combustibles-paraguay-ranking-emblemas-ventas-mic'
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

NB='\u00a0'
def num(v,d=1): return f'{v:,.{d}f}'.replace(',','X').replace('.',',').replace('X','.')
def pct(v): return ('+' if v>0 else '−')+num(abs(v))+NB+'%'
def foot(ax,t='Datos: Ministerio de Industria y Comercio. Naftas y gasoil, enero a noviembre.'): ax.text(70,1215,t,fontfamily=B,fontsize=20,color=M,va='center')
# 1 portada
fig,ax=base(1,'PARAGUAY · COMBUSTIBLES')
for i,(l,c_,z) in enumerate([('EL 2026',W,150),('EN NÚMEROS',G,150)]): ax.text(62,[330,490][i],l,fontfamily=BB,fontsize=z,color=c_,va='center')
ax.add_patch(Rectangle((70,600),140,7,color=G))
for i,l in enumerate(['Cuánto combustible se vendió,','quién ganó mercado y quién perdió.']): ax.text(70,690+i*62,l,fontfamily=B,fontweight='bold',fontsize=37,color=W,va='center')
ax.text(70,900,'Naftas y gasoil, de enero a noviembre.',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
ax.text(70,945,'Datos del Ministerio de Industria y Comercio.',fontfamily=B,fontweight='semibold',fontsize=27,color=M,va='center')
save(fig,1)
# 2 mercado
fig,ax=base(2,'EL MERCADO'); y=title(ax,['CUÁNTO SE','VENDIÓ'],size=88,step=104)
ax.text(62,y+110,'3.420',fontfamily=BB,fontsize=230,color=W,va='center')
ax.text(70,y+250,'millones de litros de naftas y gasoil',fontfamily=B,fontweight='bold',fontsize=34,color=W,va='center')
ax.text(70,y+300,'De enero a noviembre de 2026',fontfamily=B,fontweight='semibold',fontsize=26,color=M,va='center')
cards(ax,[('+2,1 % contra el mismo período de 2025','Son 70 millones de litros más'),('Las naftas crecieron 4,7 %','1.556 millones de litros'),('El gasoil quedó igual que en 2025','1.864 millones de litros')],y+370,h=130,gap=18)
foot(ax,'Datos: Ministerio de Industria y Comercio.'); save(fig,2)
# 3 ranking
L=[('PETROPAR',717.3),('SHELL',559.9),('PETROBRAS',366.4),('COPETROL',293.8),('PUMA',223.1),('SAN ISIDRO',198.0),('PETROSUR',167.2),('ECOP',165.1),('PETROCHACO',138.6),('PETROMAX',120.3)]
fig,ax=base(3,'EL RANKING'); y=title(ax,['LOS 10 EMBLEMAS','QUE MÁS VENDIERON'],size=80,step=92)
ax.text(70,y+10,'Millones de litros, enero a noviembre de 2026',fontfamily=B,fontweight='semibold',fontsize=24,color=M,va='center')
for k,(n,v) in enumerate(L):
    yy=y+75+k*78; col=G if k==0 else '#3F5E8C'
    ax.text(70,yy,str(k+1),fontfamily=BB,fontsize=40,color=M,va='center')
    ax.text(125,yy,n,fontfamily=BB,fontsize=40,color=W,va='center')
    w=520*v/717.3; rb(ax,365,yy-24,w,48,col,6)
    ax.text(365+w+16,yy,num(v),fontfamily=B,fontweight='bold',fontsize=30,color=W,va='center')
foot(ax,'Datos: Ministerio de Industria y Comercio. Naftas y gasoil.'); save(fig,3)
# 4 ganadores y perdedores
V=[('SAN ISIDRO',27.8),('PETROPAR',27.4),('PETROCHACO',16.8),('ECOP',0.6),('PETROSUR',-0.4),('PETROBRAS',-6.4),('COPETROL',-9.0),('SHELL',-9.1),('PUMA',-9.4),('PETROMAX',-23.0)]
fig,ax=base(4,'CONTRA 2025'); y=title(ax,['QUIÉN GANÓ','Y QUIÉN PERDIÓ'],size=88,step=100)
ax.text(70,y+10,'Variación del volumen, enero a noviembre',fontfamily=B,fontweight='semibold',fontsize=24,color=M,va='center')
x0=640
for k,(n,v) in enumerate(V):
    yy=y+70+k*72; col=G if v>0.5 else (RD if v<-0.5 else M)
    ax.text(70,yy,n,fontfamily=BB,fontsize=40,color=W,va='center')
    w=abs(v)*9.5; 
    if v>=0: rb(ax,x0,yy-22,max(w,4),44,col,5); ax.text(x0+max(w,4)+14,yy,pct(v),fontfamily=B,fontweight='bold',fontsize=29,color=W,va='center')
    else: rb(ax,x0-w,yy-22,max(w,4),44,col,5); ax.text(x0-max(w,4)-14,yy,pct(v),fontfamily=B,fontweight='bold',fontsize=29,color=W,va='center',ha='right')
ax.add_patch(Rectangle((x0-1,y+38),2,10*72-8,color=M))
foot(ax,'Datos: Ministerio de Industria y Comercio. Los diez emblemas de mayor volumen.'); save(fig,4)
# 5 mes a mes
MM=[334.9,350.7,356.2,282.7,277.4,282.2,343.3,306.3,322.5,300.5,263.2]; ME='ENE FEB MAR ABR MAY JUN JUL AGO SEP OCT NOV'.split()
fig,ax=base(5,'MES A MES'); y=title(ax,['MARZO ARRIBA,','NOVIEMBRE ABAJO'],size=84,step=96)
ax.text(70,y+10,'Millones de litros vendidos por mes en 2026',fontfamily=B,fontweight='semibold',fontsize=24,color=M,va='center')
yb=1010; 
for k,v in enumerate(MM):
    x=70+k*86; h=(v-150)*2.4; col=G if v==max(MM) else (RD if v==min(MM) else '#3F5E8C')
    rb(ax,x,yb-h,66,h,col,5)
    ax.text(x+33,yb-h-22,num(v,0),fontfamily=B,fontweight='bold',fontsize=23,color=W,va='center',ha='center')
    ax.text(x+33,yb+32,ME[k],fontfamily=BB,fontsize=28,color=M,va='center',ha='center')
ax.text(70,1100,'Marzo: 356 millones. Noviembre: 263, el más bajo del año.',fontfamily=B,fontweight='semibold',fontsize=25,color=W,va='center')
ax.text(70,1140,'Las columnas empiezan en 150 millones para que se vea la diferencia.',fontfamily=B,fontsize=20,color=M,va='center')
foot(ax,'Datos: Ministerio de Industria y Comercio. Diciembre todavía no se publicó.'); save(fig,5)
# 6 Petropar
SH=[14.9,15.5,21.3,29.3,24.6,21.8,19.6,23.7,22.1,21.6,18.3]
fig,ax=base(6,'LA ESTATAL'); y=title(ax,['EL AÑO','DE PETROPAR'],size=88,step=100)
ax.text(70,y+10,'Parte del mercado de naftas y gasoil, por mes',fontfamily=B,fontweight='semibold',fontsize=24,color=M,va='center')
yb=960
for k,v in enumerate(SH):
    x=70+k*86; h=v*14; col=G if v==max(SH) else '#3F5E8C'
    rb(ax,x,yb-h,66,h,col,5)
    ax.text(x+33,yb-h-22,num(v),fontfamily=B,fontweight='bold',fontsize=22,color=W,va='center',ha='center')
    ax.text(x+33,yb+32,ME[k],fontfamily=BB,fontsize=28,color=M,va='center',ha='center')
cards(ax,[('De 14,9 % en enero a 29,3 % en abril','Terminó noviembre en 18,3 %'),('En el año: 21,0 % del mercado','En 2025 tenía 16,8 %')],1035,h=78,gap=12) if False else None
for k,(t,s) in enumerate([('De 14,9 % en enero a 29,3 % en abril. En noviembre: 18,3 %.',''),('En el año tiene 21,0 % del mercado. En 2025 tenía 16,8 %.','')]):
    ax.text(70,1060+k*48,t,fontfamily=B,fontweight='semibold',fontsize=26,color=W,va='center')
foot(ax,'Datos: Ministerio de Industria y Comercio. Porcentaje del volumen mensual.'); save(fig,6)
# 7 productos
P=[('GASOIL TIPO III','El común',1601.7,-0.2),('NAFTA RON 90','',1178.7,6.3),('NAFTA RON 95','',278.9,10.2),('GASOIL TIPO I','El premium',262.0,1.8),('NAFTA RON 85','',95.7,-21.6)]
fig,ax=base(7,'LOS PRODUCTOS'); y=title(ax,['QUÉ SE CARGÓ','EN EL TANQUE'],size=88,step=100)
ax.text(70,y+10,'Millones de litros y variación contra 2025',fontfamily=B,fontweight='semibold',fontsize=24,color=M,va='center')
for k,(n,s,v,p) in enumerate(P):
    yy=y+60+k*150; rb(ax,60,yy,960,128,CARD); ax.add_patch(Rectangle((60,yy),10,128,color=G if p>0.5 else (RD if p<-0.5 else M)))
    ax.text(100,yy+46,n,fontfamily=BB,fontsize=46,color=W,va='center')
    rb(ax,100,yy+88,500*v/1601.7,16,'#3F5E8C',4)
    ax.text(835,yy+64,num(v),fontfamily=BB,fontsize=58,color=W,va='center',ha='right')
    ax.text(990,yy+64,pct(p),fontfamily=B,fontweight='bold',fontsize=30,color=G if p>0.5 else (RD if p<-0.5 else M),va='center',ha='right')
foot(ax); save(fig,7)
# 8 departamentos
Dp=[('CENTRAL',1028.7,5.5),('ALTO PARANÁ',507.1,5.7),('ASUNCIÓN',323.7,-15.0),('CAAGUAZÚ',275.5,9.9),('ITAPÚA',258.8,2.7)]
fig,ax=base(8,'EL MAPA'); y=title(ax,['DÓNDE SE','VENDE MÁS'],size=88,step=100)
ax.text(70,y+10,'Millones de litros y variación contra 2025',fontfamily=B,fontweight='semibold',fontsize=24,color=M,va='center')
for k,(n,v,p) in enumerate(Dp):
    yy=y+60+k*150; rb(ax,60,yy,960,128,CARD); ax.add_patch(Rectangle((60,yy),10,128,color=G if p>0 else RD))
    ax.text(100,yy+46,n,fontfamily=BB,fontsize=46,color=W,va='center')
    rb(ax,100,yy+88,500*v/1028.7,16,'#3F5E8C',4)
    ax.text(835,yy+64,num(v),fontfamily=BB,fontsize=58,color=W,va='center',ha='right')
    ax.text(990,yy+64,pct(p),fontfamily=B,fontweight='bold',fontsize=30,color=G if p>0 else RD,va='center',ha='right')
foot(ax,'Datos: Ministerio de Industria y Comercio. Central concentra el 30 % del país.'); save(fig,8)
# 9 fuera del surtidor
fig,ax=base(9,'MÁS ALLÁ DEL SURTIDOR'); y=title(ax,['EL AÑO EN','CUATRO DATOS'],size=88,step=100)
cards(ax,[('2.880 estaciones habilitadas','Registro del MIC a noviembre'),('9,29 metros: el río Paraguay en Asunción','Superó en diciembre el récord de 1983'),('8 % de biodiésel en el gasoil','Rige desde el 1 de enero de 2027'),('Nueva fórmula para el E-85','Puede llevar entre 51 % y 83 % de etanol')],y+50)
save(fig,9)
# 10 cierre
fig,ax=base(10,'')
ax.text(540,400,'GRACIAS POR',fontfamily=BB,fontsize=104,color=W,va='center',ha='center')
ax.text(540,510,'LEERNOS EN 2026',fontfamily=BB,fontsize=104,color=G,va='center',ha='center')
ax.add_patch(Rectangle((430,590),220,6,color=G))
ax.text(540,690,'Todos los datos, por emblema y departamento:',fontfamily=B,fontweight='semibold',fontsize=28,color=M,va='center',ha='center')
ax.text(540,760,'energiaslatam.com',fontfamily=B,fontweight='bold',fontsize=58,color=W,va='center',ha='center')
ax.text(540,930,'¡Feliz 2027!',fontfamily=BB,fontsize=90,color=G,va='center',ha='center')
ax.text(540,1080,'Link en la bio',fontfamily=B,fontweight='bold',fontsize=32,color=W,va='center',ha='center')
save(fig,10); print('ok')
