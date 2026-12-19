# Newsletter N° 21 (sábado 19/12/2026). Toma el N° 20 como molde.
# los bloques de anunciantes quedan exactamente igual.
# Uso: python3 herramientas/newsletter_n15.py   (desde la raiz del repo)
import json, re, html
R='/home/claude/larevista-notas/'
h=open(R+'site/newsletter-n20-1712.html',encoding='utf-8').read()
N={x['id']:x for x in json.load(open(R+'notas.json',encoding='utf-8'))}
UTM='n21'; NB=' '
def url(i): return f'https://energiaslatam.com/n/{i}?utm_source=newsletter&amp;utm_medium=email&amp;utm_campaign={UTM}'
def img(i,n=1): return f'https://raw.githubusercontent.com/EnergiasPy/larevista-notas/main/img/{i}-{n}.jpg'
def esc(t): return html.escape(t,quote=False).replace(' %',NB+'%')
def sub1(pat,rep,s,flags=re.S):
    out,n=re.subn(pat,lambda m:rep,s,count=1,flags=flags)
    assert n==1, 'no encontre: '+pat[:60]
    return out

DEST='2026-12-19-tormenta-asuncion-central-raudales-luque-limpio-muerto-nemby-agua-en-la-playa-estacion-de-servicio'
TAMBIEN=['2026-12-18-ande-codigo-rojo-tormenta-230-cuadrillas-sin-cortes-preventivos-intermitencias-estacion-de-servicio',
         '2026-12-18-brasil-mato-grosso-do-sul-etanol-mas-barato-diesel-menos-que-paraguay-frontera-pedro-juan',
         '2026-12-17-petrosur-lista-precios-sugeridos-gasoil-8685-observatorio-mic-9490-diferencia']
MAS=['2026-12-18-tormenta-hoy-dmh-150-mm-100-kmh-granizo-como-operar-estacion-de-servicio-durante-temporal',
     '2026-12-17-argentina-es-ley-biocombustibles-etanol-15-biodiesel-10-que-cambia-estaciones',
     '2026-12-14-py08-cortada-jejui-desvio-py22-san-pablo-camiones-pesados-cisternas',
     '2026-12-16-autos-electricos-paraguay-2026-importacion-cadam-puntos-de-carga-estaciones']
PEND=[i for i in [DEST]+TAMBIEN+MAS if N[i]['estado']!='publicada']
if PEND: print('OJO, todavia en borrador:',PEND)

# 1) encabezado
h=h.replace('<title>La Estación del Futuro · N° 20</title>','<title>La Estación del Futuro · N° 21</title>')
assert 'NEWSLETTER · N° 20 · JUEVES 17 DE DICIEMBRE 2026' in h
h=h.replace('NEWSLETTER · N° 20 · JUEVES 17 DE DICIEMBRE 2026','NEWSLETTER · N° 21 · SÁBADO 19 DE DICIEMBRE 2026')
h=sub1(r'(?<=<div style="display:none;max-height:0;overflow:hidden">).*?(?=</div>)',
 'Raudales toda la noche en Asunción y Central: Luque y Limpio bajo agua, un muerto en Ñemby y qué hace la estación con agua en la playa. Además: la ANDE en código rojo y el diésel brasileño en la frontera.',h)
h=sub1(r'(?<=<p style="margin:0 0 6px 0;font-size:16px;line-height:1.55">).*?(?=</p></td></tr>)',
 'La tormenta anunciada llegó de madrugada y dejó Asunción y Central bajo agua: raudales que cubrieron vehículos en Luque y Limpio, un ómnibus varado en Mariscal López, cortes de luz y un hombre muerto electrocutado en Ñemby. La DMH midió unos 130&nbsp;mm preliminares el viernes y renovó el aviso a las 06:00. Esta edición es para quien abre hoy la estación: qué hacer con agua sobre las tapas de los tanques, sumps llenos y la cisterna esperando. Además, la ANDE en código rojo con aviso de intermitencias, el diésel brasileño más barato que el nuestro en la frontera y la lista de precios de Petrosur frente al observatorio del MIC.',h)

# 2) lo mas importante en 30 segundos
B=[('🌧️','La tormenta:','raudales toda la noche en Asunción y Central; vehículos cubiertos por el agua en Luque y Limpio, ómnibus varado en Mariscal López y <b>un muerto electrocutado en Ñemby</b>. DMH: unos <b>130 mm</b> preliminares el viernes, aviso renovado a las 06:00.'),
   ('💧','Agua en la playa:','con las tapas bajo agua no se vende de ese tanque hasta medir con pasta; sumps llenos se achican y revisan antes de energizar; con raudal activo, la cisterna no descarga. Fotos de todo antes de limpiar.'),
   ('⚡','ANDE en código rojo:','230 cuadrillas y sin cortes preventivos, pero Félix Sosa avisó que la red reparada de apuro tras el 8/12 <b>puede volver a fallar</b>. Protección contra sobretensiones, UPS y generador probado.'),
   ('🇧🇷','Frontera:','en Mato Grosso do Sul el etanol es el más barato de Brasil (R$ 4,18 = <b>G. 4.620</b>) y el diésel S10 de Campo Grande (G. 7.150 a 8.600) sale <b>menos que el gasoil tipo III</b> de Asunción.'),
   ('⛽','Petrosur y el MIC:','la lista de la empresa dice gasoil tipo III a <b>G. 8.685</b>; el observatorio del MIC lo muestra a <b>G. 9.490</b>. Corregimos nuestro panel: ya no señala a un «más caro» cuando seis emblemas empatan.'),
   ('🇦🇷','Argentina:','es ley el nuevo régimen de biocombustibles: <b>15 %</b> de etanol y <b>10 %</b> de biodiésel a los 12 meses. El «quinto surtidor» es opcional. En Paraguay no cambia nada.'),
   ('🛣️','PY08 y PY22:','el paso San Pablo–Yacaré Ñe\'ẽ ya no sirve como desvío. El MOPC prepara balsas gratuitas para vehículos livianos; <b>sin paso para cisternas</b>.'),
   ('📅','Faltan 12 días:','el 31 vence el ISC en cero del gasoil. El 1 de enero vuelven unos <b>G. 680 por litro</b>, si no hay prórroga.')]
bul=''.join(f'<div style="margin-top:{8 if k==0 else 6}px">{e} <b>{t}</b> {x}</div>' for k,(e,t,x) in enumerate(B))
h=sub1(r'(?<=LO MÁS IMPORTANTE EN 30 SEGUNDOS</b>\n).*?(?=\n</td></tr></table></td></tr>\n<tr><td style="padding:0 28px"><div[^>]*>LA NOTA DESTACADA)',bul,h)

# 3) nota destacada
n=N[DEST]
dest=(f'<tr><td style="padding:16px 28px 6px 28px"><a href="{url(DEST)}"><img src="{img(DEST)}" width="544" alt="" style="display:block;width:100%;height:auto;border:0;border-radius:4px"></a>\n'
 f'<div style="margin-top:12px;font-size:11px;font-weight:bold;letter-spacing:1.5px;color:#3A963E;text-transform:uppercase">{esc(n["cat"])}</div>\n'
 f'<a href="{url(DEST)}" style="display:block;margin-top:4px;font-size:22px;line-height:1.25;font-weight:bold;color:#0F213D;text-decoration:none">{esc(n["titulo"])}</a>\n'
 f'<p style="margin:8px 0 14px 0;font-size:15px;line-height:1.55;color:#33475B">{esc(n["bajada"])}</p>\n'
 f'<a href="{url(DEST)}" style="display:inline-block;background:#3A963E;color:#ffffff;text-decoration:none;font-weight:bold;font-size:15px;padding:12px 22px;border-radius:4px">Leer la nota completa</a></td></tr>')
h=sub1(r'<tr><td style="padding:16px 28px 6px 28px"><a href=.*?Leer la nota completa</a></td></tr>',dest,h)

# 4) tambien en esta edicion (con miniatura)
def item(i):
    n=N[i]
    return ('<tr><td style="padding:0 28px 18px 28px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>\n'
     f'<td width="150" valign="top" style="padding-right:16px"><a href="{url(i)}"><img src="{img(i)}" width="150" alt="" style="display:block;width:150px;height:auto;border:0;border-radius:4px"></a></td>\n'
     f'<td valign="top" style="font-family:Arial,Helvetica,sans-serif"><div style="font-size:11px;font-weight:bold;letter-spacing:1.5px;color:#3A963E;text-transform:uppercase">{esc(n["cat"])}</div>\n'
     f'<a href="{url(i)}" style="display:block;margin-top:4px;font-size:17px;line-height:1.3;font-weight:bold;color:#0F213D;text-decoration:none">{esc(n["titulo"])}</a>\n'
     f'<a href="{url(i)}" style="display:inline-block;margin-top:6px;font-size:14px;color:#3A963E;font-weight:bold;text-decoration:none">Leer →</a></td></tr></table></td></tr>')
MASH='<tr><td style="padding:0 28px 18px 28px"><div style="font-size:12px;font-weight:bold;letter-spacing:2px;color:#0F213D;padding-bottom:6px">MÁS NOTAS</div>'
a=h.index('TAMBIÉN EN ESTA EDICIÓN</div></td></tr>')+len('TAMBIÉN EN ESTA EDICIÓN</div></td></tr>')
b=h.index(MASH)
h=h[:a]+'\n'+''.join(item(i) for i in TAMBIEN)+'\n'+h[b:]

# 5) mas notas (solo texto)
PATROCINADAS={}
def linea(i):
    n=N[i]; k=PATROCINADAS.get(i,n['cat'])
    return (f'<div style="padding:7px 0;border-bottom:1px solid #E3E8EE;font-size:15px;line-height:1.35"><a href="{url(i)}" style="color:#0F213D;text-decoration:none">'
            f'<b style="color:#3A963E;font-size:11px;letter-spacing:1px;text-transform:uppercase">{esc(k)}</b><br>{esc(n["titulo"])}</a></div>')
a=h.index(MASH)+len(MASH); b=h.index('</td></tr>',a)
h=h[:a]+''.join(linea(i) for i in MAS)+h[b:]

# 6) resto: utm, mapa y despedida
assert 'utm_campaign=n20' in h
h=h.replace('utm_campaign=n20','utm_campaign='+UTM)
assert 'Hasta el sábado,' in h; h=h.replace('Hasta el sábado,','Hasta el lunes,')
open(R+'site/newsletter-n21-1912.html','w',encoding='utf-8').write(h)
print('ok', len(h),'bytes')

# 7) variante "sumate" para las listas que todavia no estan inscriptas (pedido de Diego 19/11)
CTA='https://energiaslatam.com/newsletter?utm_source=newsletter&amp;utm_medium=email&amp;utm_campaign=n21sumate'
caja=('\n<div style="margin:16px 0 4px 0;padding:18px 20px;background:#EAF6EA;border-left:4px solid #3A963E;border-radius:4px;font-family:Arial,Helvetica,sans-serif">\n'
 '<div style="font-size:18px;font-weight:bold;color:#0F213D;line-height:1.3">Sumate y no te lo pierdas</div>\n'
 '<div style="margin-top:8px;font-size:14px;line-height:1.55;color:#33475B">Esta es una edición de La Estación del Futuro, el newsletter del sector de combustibles y estaciones de servicio. Si querés recibirlo gratis cada lunes, jueves y sábado, anotate con un clic.</div>\n'
 f'<a href="{CTA}" style="display:inline-block;margin-top:14px;background:#3A963E;color:#ffffff;text-decoration:none;font-weight:bold;font-size:15px;padding:12px 22px;border-radius:4px">Quiero recibirlo gratis</a>\n</div>')
s=h
ancla='</p></td></tr>\n<tr><td style="padding:4px 28px 18px 28px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border-top:1px solid #E3E8EE'
assert s.count(ancla)==1
s=s.replace(ancla,'</p>'+caja+ancla[4:])
desp='<tr><td style="padding:0 28px 26px 28px;font-size:15px;line-height:1.5">Hasta el lunes,'
assert s.count(desp)==1
s=s.replace(desp,'<tr><td style="padding:0 28px 22px 28px">'+caja.replace('margin:16px 0 4px 0','margin:0')+'</td></tr>\n'+desp)
pie='Recibís este mail porque te inscribiste en Energías Paraguay o en energiaslatam.com.'
assert s.count(pie)==1
s=s.replace(pie,'Recibís este mail porque tu contacto forma parte de la comunidad de Energías Paraguay.')
open(R+'site/newsletter-n21-1912-sumate.html','w',encoding='utf-8').write(s)
print('ok sumate', len(s),'bytes')
