# Newsletter N° 24 (lunes 28/12/2026). Toma el N° 23 como molde; anunciantes igual.
import json, re, html
R='/home/claude/larevista-notas/'
h=open(R+'site/newsletter-n23-2412.html',encoding='utf-8').read()
N={x['id']:x for x in json.load(open(R+'notas.json',encoding='utf-8'))}
UTM='n24'; NB=' '
def url(i): return f'https://energiaslatam.com/n/{i}?utm_source=newsletter&amp;utm_medium=email&amp;utm_campaign={UTM}'
def img(i,n=1): return f'https://raw.githubusercontent.com/EnergiasPy/larevista-notas/main/img/{i}-{n}.jpg'
def esc(t): return html.escape(t,quote=False).replace(' %',NB+'%')
def sub1(pat,rep,s,flags=re.S):
    out,n=re.subn(pat,lambda m:rep,s,count=1,flags=flags)
    assert n==1, 'no encontre: '+pat[:60]
    return out

HOY='2026-12-28-rio-paraguay-9-20-metros-75-por-ciento-puertos-fuera-de-servicio-cafym-combustible-villeta'
DEST='2026-12-27-termina-rebaja-petropar-500-vence-isc-diesel-31-diciembre-precios-semana'
TAMBIEN=([HOY] if N[HOY]['estado']=='publicada' else [])+['2026-12-26-suspenden-navegacion-parana-puente-chaco-corrientes-combustible-paraguay-barcazas',
         '2026-12-25-rio-paraguay-supera-record-historico-1983-9-02-metros-asuncion-bajante-2024-combustible',
         '2026-12-26-caf-prestamo-263-millones-ande-linea-500-kv-emboscada-horqueta-norte-chaco']
MAS=['2026-12-24-rio-paraguay-iguala-record-1983-9-01-metros-puertos-fuera-de-servicio-villeta-combustible',
     '2026-12-24-peru-tanques-kerosene-transporte-combustible-emergencia-el-nino-que-puede-copiar-paraguay',
     '2026-12-24-mensaje-navidad-apesa-victor-yambay-estaciones-de-servicio-paraguay']
if N[HOY]['estado']!='publicada': print('AVISO: la nota de hoy sigue en borrador y no entra')
# el titulo de la nota dice 'Hoy termina' (salio el domingo): en el mail del lunes va en pasado
N[DEST]=dict(N[DEST],titulo='Terminó la rebaja de Petropar y el jueves vence el ISC 0 % del diésel: cómo quedan los precios esta semana',bajada='Desde hoy las estaciones adheridas vuelven al precio anterior. El 31 vence el impuesto en cero del diésel y no hay prórroga anunciada.')
PEND=[i for i in [DEST]+TAMBIEN+MAS if N[i]['estado']!='publicada']
if PEND: print('OJO, todavia en borrador:',PEND)

# 1) encabezado
h=h.replace('<title>La Estación del Futuro · N° 23</title>','<title>La Estación del Futuro · N° 24</title>')
assert 'NEWSLETTER · N° 23 · JUEVES 24 DE DICIEMBRE 2026' in h
h=h.replace('NEWSLETTER · N° 23 · JUEVES 24 DE DICIEMBRE 2026','NEWSLETTER · N° 24 · LUNES 28 DE DICIEMBRE 2026')
h=sub1(r'(?<=<div style="display:none;max-height:0;overflow:hidden">).*?(?=</div>)',
 'Hoy Petropar vuelve al precio anterior y el jueves vence el ISC 0 % del diésel. El río llegó a 9,20 m y los armadores advierten por los puertos.',h)
h=sub1(r'(?<=<p style="margin:0 0 6px 0;font-size:16px;line-height:1.55">).*?(?=</p></td></tr>)',
 'Arranca la última semana del año con dos fechas para anotar. Hoy lunes las estaciones adheridas a la promoción de Petropar vuelven al precio anterior, y el jueves 31 vence el impuesto en cero del diésel común. No hay prórroga anunciada de ninguna de las dos. Mientras tanto, el río Paraguay llegó a 9,20&nbsp;m en Asunción, y los armadores advierten que con 9,50&nbsp;m la mayoría de los puertos no podría operar. A eso se suma la navegación suspendida en el Paraná, por donde sube el combustible. Hasta ahora no se informaron faltantes. En esta edición: qué cambia en el precio, qué pasa con la logística y qué conviene hacer antes del feriado.',h)
B=[('⛽','Petropar:','desde hoy, las 188 estaciones adheridas vuelven al precio anterior. El Diésel Porã queda en <b>G. 8.685</b>.'),
   ('🗓️','Jueves 31:','vence el ISC en 0 % del diésel común, unos <b>G. 680 por litro</b>. No hay prórroga anunciada.'),
   ('🌊','El río:','<b>9,20 m</b> en Asunción el domingo, récord histórico. El pronóstico oficial es de 9,60 m.'),
   ('🛳️','Puertos:','con 9,50 a 9,70 m, cerca del <b>75 %</b> podría quedar fuera de servicio, según los armadores.'),
   ('🚫','Paraná:','la navegación sigue suspendida bajo el puente Chaco–Corrientes, por donde suben los convoyes.'),
   ('✅','Combustible:','no se informaron faltantes, cupos ni demoras.'),
   ('📞','Hoy:','preguntá de qué terminal sale tu producto, medí los tanques y pedí lo normal.'),
   ('⚡','ANDE:','CAF presta <b>USD 263 millones</b> para la línea de 500 kV Emboscada–Horqueta.')]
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
assert 'utm_campaign=n23' in h
h=h.replace('utm_campaign=n23','utm_campaign='+UTM)
assert 'Hasta el lunes,' in h; h=h.replace('Hasta el lunes,','Hasta la próxima,')
open(R+'site/newsletter-n24-2812.html','w',encoding='utf-8').write(h)
print('ok', len(h),'bytes')

# 7) variante "sumate" para las listas que todavia no estan inscriptas (pedido de Diego 19/11)
CTA='https://energiaslatam.com/newsletter?utm_source=newsletter&amp;utm_medium=email&amp;utm_campaign=n24sumate'
caja=('\n<div style="margin:16px 0 4px 0;padding:18px 20px;background:#EAF6EA;border-left:4px solid #3A963E;border-radius:4px;font-family:Arial,Helvetica,sans-serif">\n'
 '<div style="font-size:18px;font-weight:bold;color:#0F213D;line-height:1.3">Sumate y no te lo pierdas</div>\n'
 '<div style="margin-top:8px;font-size:14px;line-height:1.55;color:#33475B">Esta es una edición de La Estación del Futuro, el newsletter del sector de combustibles y estaciones de servicio. Si querés recibirlo gratis cada lunes y viernes, anotate con un clic.</div>\n'
 f'<a href="{CTA}" style="display:inline-block;margin-top:14px;background:#3A963E;color:#ffffff;text-decoration:none;font-weight:bold;font-size:15px;padding:12px 22px;border-radius:4px">Quiero recibirlo gratis</a>\n</div>')
s=h
ancla='</p></td></tr>\n<tr><td style="padding:4px 28px 18px 28px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border-top:1px solid #E3E8EE'
assert s.count(ancla)==1
s=s.replace(ancla,'</p>'+caja+ancla[4:])
desp='<tr><td style="padding:0 28px 26px 28px;font-size:15px;line-height:1.5">Hasta la próxima,'
assert s.count(desp)==1
s=s.replace(desp,'<tr><td style="padding:0 28px 22px 28px">'+caja.replace('margin:16px 0 4px 0','margin:0')+'</td></tr>\n'+desp)
pie='Recibís este mail porque te inscribiste en Energías Paraguay o en energiaslatam.com.'
assert s.count(pie)==1
s=s.replace(pie,'Recibís este mail porque tu contacto forma parte de la comunidad de Energías Paraguay.')
open(R+'site/newsletter-n24-2812-sumate.html','w',encoding='utf-8').write(s)
print('ok sumate', len(s),'bytes')
