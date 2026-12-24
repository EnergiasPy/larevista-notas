# Newsletter N° 23 (jueves 24/12/2026). Toma el N° 22 como molde; anunciantes igual.
import json, re, html
R='/home/claude/larevista-notas/'
h=open(R+'site/newsletter-n22-2212.html',encoding='utf-8').read()
N={x['id']:x for x in json.load(open(R+'notas.json',encoding='utf-8'))}
UTM='n23'; NB=' '
def url(i): return f'https://energiaslatam.com/n/{i}?utm_source=newsletter&amp;utm_medium=email&amp;utm_campaign={UTM}'
def img(i,n=1): return f'https://raw.githubusercontent.com/EnergiasPy/larevista-notas/main/img/{i}-{n}.jpg'
def esc(t): return html.escape(t,quote=False).replace(' %',NB+'%')
def sub1(pat,rep,s,flags=re.S):
    out,n=re.subn(pat,lambda m:rep,s,count=1,flags=flags)
    assert n==1, 'no encontre: '+pat[:60]
    return out

DEST='2026-12-24-puertos-rio-paraguay-9-metros-que-pasa-con-el-combustible-terminales-villeta-san-antonio-pilar'
TAMBIEN=['2026-12-23-catastrofe-climatica-paraguay-decreto-7387-que-cambia-estaciones-de-servicio-120-dias-rio-paraguay',
         '2026-12-23-ventas-combustibles-noviembre-2026-petropar-pierde-43-gasoil-igual-precio-ranking-emblemas-mic',
         '2026-12-23-petropar-baja-500-guaranies-navidad-precios-diesel-naftas-23-al-27-diciembre-estaciones-adheridas']
MAS=['2026-12-22-pasos-fronterizos-argentina-cerrados-crecida-puente-encarnacion-posadas-cargas-glp-estaciones',
     '2026-12-23-empresas-energia-mas-grandes-sudamerica-facturacion-2025-itaipu-petrobras-ypf-pdvsa']
PEND=[i for i in [DEST]+TAMBIEN+MAS if N[i]['estado']!='publicada']
if PEND: print('OJO, todavia en borrador:',PEND)

# 1) encabezado
h=h.replace('<title>La Estación del Futuro · N° 22</title>','<title>La Estación del Futuro · N° 23</title>')
assert 'NEWSLETTER · N° 22 · MARTES 22 DE DICIEMBRE 2026' in h
h=h.replace('NEWSLETTER · N° 22 · MARTES 22 DE DICIEMBRE 2026','NEWSLETTER · N° 23 · JUEVES 24 DE DICIEMBRE 2026')
h=sub1(r'(?<=<div style="display:none;max-height:0;overflow:hidden">).*?(?=</div>)',
 'El río amaneció en 8,93 m en Asunción. Desde los 9 m algunos puertos quedarían restringidos. Qué se sabe del combustible y qué hacer hoy en tu estación.',h)
h=sub1(r'(?<=<p style="margin:0 0 6px 0;font-size:16px;line-height:1.55">).*?(?=</p></td></tr>)',
 'El río Paraguay amaneció hoy en 8,93&nbsp;m en Asunción, a 8 centímetros del récord de 1983. Desde los 9&nbsp;m, según los armadores fluviales, algunos puertos quedan restringidos, y buena parte del combustible del país entra por el río. Hasta ahora no se anunciaron cortes ni cupos, pero tampoco hay una cifra pública de cuántos días de stock tenemos. En esta edición: qué se sabe, qué falta responder y qué conviene hacer hoy, antes de las fiestas. Además: el Decreto 7387, las ventas de noviembre por emblema y la rebaja de Petropar hasta el domingo. Que tengas una Navidad tranquila, y un abrazo grande si la crecida te tocó de cerca.',h)
B=[('🛳️','Puertos:','el río está a 7 cm de los <b>9 m</b>, la altura desde la que algunos quedarían restringidos. Pilar es la alternativa con más margen.'),
   ('📈','El pico:','de <b>9,50 a 9,70 m</b> en Asunción, entre el 26 de diciembre y el 5 de enero.'),
   ('⛽','El consumo:','en noviembre se vendieron unos <b>8,8 millones de litros por día</b>. No hay una cifra pública de días de stock.'),
   ('📞','Hoy:','llamá a tu distribuidora, calculá tus días de stock por producto y pedí lo justo para las fiestas.'),
   ('🚨','Decreto 7387:','catástrofe climática en todo el país por <b>120 días</b>. No es un estado de excepción.'),
   ('⚡','Si entró agua:','no despaches hasta que un técnico revise los equipos, aunque haya vuelto la luz.'),
   ('📊','Noviembre:','263,2 millones de litros, el mes más bajo del año. Petropar vendió <b>43 % menos</b> gasoil común que en octubre.'),
   ('🎄','Petropar:','G. 500 menos por litro hasta el domingo 27, en 188 estaciones adheridas.')]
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
assert 'utm_campaign=n22' in h
h=h.replace('utm_campaign=n22','utm_campaign='+UTM)
assert 'Hasta el jueves,' in h; h=h.replace('Hasta el jueves,','Hasta el lunes,')
open(R+'site/newsletter-n23-2412.html','w',encoding='utf-8').write(h)
print('ok', len(h),'bytes')

# 7) variante "sumate" para las listas que todavia no estan inscriptas (pedido de Diego 19/11)
CTA='https://energiaslatam.com/newsletter?utm_source=newsletter&amp;utm_medium=email&amp;utm_campaign=n23sumate'
caja=('\n<div style="margin:16px 0 4px 0;padding:18px 20px;background:#EAF6EA;border-left:4px solid #3A963E;border-radius:4px;font-family:Arial,Helvetica,sans-serif">\n'
 '<div style="font-size:18px;font-weight:bold;color:#0F213D;line-height:1.3">Sumate y no te lo pierdas</div>\n'
 '<div style="margin-top:8px;font-size:14px;line-height:1.55;color:#33475B">Esta es una edición de La Estación del Futuro, el newsletter del sector de combustibles y estaciones de servicio. Si querés recibirlo gratis cada lunes y viernes, anotate con un clic.</div>\n'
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
open(R+'site/newsletter-n23-2412-sumate.html','w',encoding='utf-8').write(s)
print('ok sumate', len(s),'bytes')
