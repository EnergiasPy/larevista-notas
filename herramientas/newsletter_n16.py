# Newsletter N° 16 (lunes 07/12/2026). Toma el N° 15 como molde.
# los bloques de anunciantes quedan exactamente igual.
# Uso: python3 herramientas/newsletter_n15.py   (desde la raiz del repo)
import json, re, html
R='/home/claude/larevista-notas/'
h=open(R+'site/newsletter-n15-0512.html',encoding='utf-8').read()
N={x['id']:x for x in json.load(open(R+'notas.json',encoding='utf-8'))}
UTM='n16'; NB=' '
def url(i): return f'https://energiaslatam.com/n/{i}?utm_source=newsletter&amp;utm_medium=email&amp;utm_campaign={UTM}'
def img(i,n=1): return f'https://raw.githubusercontent.com/EnergiasPy/larevista-notas/main/img/{i}-{n}.jpg'
def esc(t): return html.escape(t,quote=False).replace(' %',NB+'%')
def sub1(pat,rep,s,flags=re.S):
    out,n=re.subn(pat,lambda m:rep,s,count=1,flags=flags)
    assert n==1, 'no encontre: '+pat[:60]
    return out

DEST='2026-12-07-que-hay-debajo-de-una-estacion-de-servicio'
TAMBIEN=['2026-12-06-cuanto-cuesta-abrir-estacion-servicio-paraguay-presupuesto',
         '2026-12-06-chile-estaciones-servicio-descuentos-bancos-apps-precio-ley',
         '2026-12-04-petropar-descuento-500-naftas-caacupe-margen-estacion']
MAS=['2026-12-03-margen-estaciones-72-yambay-apesa-diesel',
     '2026-12-03-stock-caacupe-31-diciembre-dos-compras-lineas-credito',
     '2026-12-04-uruguay-nafta-baja-gasoil-congelado-brecha-ursea']
PEND=[i for i in [DEST]+TAMBIEN+MAS if N[i]['estado']!='publicada']
if PEND: print('OJO, todavia en borrador:',PEND)

# 1) encabezado
h=h.replace('<title>La Estación del Futuro · N° 15</title>','<title>La Estación del Futuro · N° 16</title>')
assert 'NEWSLETTER · N° 15 · SÁBADO 5 DE DICIEMBRE 2026' in h
h=h.replace('NEWSLETTER · N° 15 · SÁBADO 5 DE DICIEMBRE 2026','NEWSLETTER · N° 16 · LUNES 7 DE DICIEMBRE 2026')
h=sub1(r'(?<=<div style="display:none;max-height:0;overflow:hidden">).*?(?=</div>)',
 'Cuánto cuesta abrir una estación y qué hay debajo de la playa, en un esquema interactivo. Y mañana a las 10:00 se libera la Ruta 2.',h)
h=sub1(r'(?<=<p style="margin:0 0 6px 0;font-size:16px;line-height:1.55">).*?(?=</p></td></tr>)',
 'Esta edición va de fondo, no de pizarra. Calculamos cuánto cuesta abrir una estación mediana en Paraguay —entre US$ 600.000 y US$ 1 millón de obra, sin terreno— y por qué el presupuesto no termina en el surtidor. Y armamos un esquema interactivo para recorrer, capa por capa, lo que hay debajo de una estación: justamente donde se entierra buena parte de esa plata. Además, cómo compiten las bencineras en Chile cuando el precio lo fija la ley.',h)

# 2) lo mas importante en 30 segundos
B=[('🏗️','Abrir una estación:','entre <b>US$ 600.000 y US$ 1 millón</b> de obra y equipamiento para una estación mediana, sin terreno. Después, el stock: 60.000 litros inmovilizan <b>G. 390 millones</b>.'),
   ('📍','Y antes que nada, dónde:','el <b>Decreto 1.400</b> suspende por 60 meses, desde marzo de 2024, las nuevas estaciones en zonas urbanas.'),
   ('🔎','Qué hay debajo:','tanques de doble pared, cámaras de contención, detección de pérdidas, separador y eléctrica antiexplosiva. <b>Recorrelo en el interactivo.</b>'),
   ('🧾','El costo fiscal del ISC:','el director de la DNIT, Óscar Orué, estimó en <b>al menos US$ 7 millones</b> lo que el Estado deja de recaudar con el gasoil en 0&nbsp;% hasta el 31 de diciembre.'),
   ('🚧','Mañana martes a las 10:00:','se libera la PY02 para los camiones de combustible. Todas las bocas del tramo van a pedir reposición a la vez.'),
   ('🌱','Miércoles 9:','carga demostrativa de <b>biodiésel B100</b> en el puerto TLP de Villeta.'),
   ('🇨🇱','En Chile:','con el precio topeado por ley, las cadenas compiten con descuentos de bancos y apps de hasta <b>$ 300 por litro</b>.')]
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
assert 'utm_campaign=n15' in h
h=h.replace('utm_campaign=n15','utm_campaign='+UTM)
assert 'Hasta el lunes,' in h; h=h.replace('Hasta el lunes,','Hasta el jueves,')
open(R+'site/newsletter-n16-0712.html','w',encoding='utf-8').write(h)
print('ok', len(h),'bytes')

# 7) variante "sumate" para las listas que todavia no estan inscriptas (pedido de Diego 19/11)
CTA='https://energiaslatam.com/newsletter?utm_source=newsletter&amp;utm_medium=email&amp;utm_campaign=n16sumate'
caja=('\n<div style="margin:16px 0 4px 0;padding:18px 20px;background:#EAF6EA;border-left:4px solid #3A963E;border-radius:4px;font-family:Arial,Helvetica,sans-serif">\n'
 '<div style="font-size:18px;font-weight:bold;color:#0F213D;line-height:1.3">Sumate y no te lo pierdas</div>\n'
 '<div style="margin-top:8px;font-size:14px;line-height:1.55;color:#33475B">Esta es una edición de La Estación del Futuro, el newsletter del sector de combustibles y estaciones de servicio. Si querés recibirlo gratis cada lunes, jueves y sábado, anotate con un clic.</div>\n'
 f'<a href="{CTA}" style="display:inline-block;margin-top:14px;background:#3A963E;color:#ffffff;text-decoration:none;font-weight:bold;font-size:15px;padding:12px 22px;border-radius:4px">Quiero recibirlo gratis</a>\n</div>')
s=h
ancla='</p></td></tr>\n<tr><td style="padding:4px 28px 18px 28px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border-top:1px solid #E3E8EE'
assert s.count(ancla)==1
s=s.replace(ancla,'</p>'+caja+ancla[4:])
desp='<tr><td style="padding:0 28px 26px 28px;font-size:15px;line-height:1.5">Hasta el jueves,'
assert s.count(desp)==1
s=s.replace(desp,'<tr><td style="padding:0 28px 22px 28px">'+caja.replace('margin:16px 0 4px 0','margin:0')+'</td></tr>\n'+desp)
pie='Recibís este mail porque te inscribiste en Energías Paraguay o en energiaslatam.com.'
assert s.count(pie)==1
s=s.replace(pie,'Recibís este mail porque tu contacto forma parte de la comunidad de Energías Paraguay.')
open(R+'site/newsletter-n16-0712-sumate.html','w',encoding='utf-8').write(s)
print('ok sumate', len(s),'bytes')
