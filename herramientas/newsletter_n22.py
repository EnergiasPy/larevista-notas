# Newsletter N° 22 (martes 22/12/2026). Toma el N° 21 como molde; anunciantes igual.
import json, re, html
R='/home/claude/larevista-notas/'
h=open(R+'site/newsletter-n21-2012.html',encoding='utf-8').read()
N={x['id']:x for x in json.load(open(R+'notas.json',encoding='utf-8'))}
UTM='n22'; NB=' '
def url(i): return f'https://energiaslatam.com/n/{i}?utm_source=newsletter&amp;utm_medium=email&amp;utm_campaign={UTM}'
def img(i,n=1): return f'https://raw.githubusercontent.com/EnergiasPy/larevista-notas/main/img/{i}-{n}.jpg'
def esc(t): return html.escape(t,quote=False).replace(' %',NB+'%')
def sub1(pat,rep,s,flags=re.S):
    out,n=re.subn(pat,lambda m:rep,s,count=1,flags=flags)
    assert n==1, 'no encontre: '+pat[:60]
    return out

DEST='2026-12-22-costanera-asuncion-cota-64-rio-paraguay-pronostico-9-95-record-1983'
TAMBIEN=['2026-12-21-rio-paraguay-8-50-metros-asuncion-record-1983-pronostico-9-50-estaciones-de-servicio',
         '2026-12-21-petropar-jet-a1-combustible-aviacion-cancela-laboratorio-licitacion-desierta',
         '2026-12-20-cierre-paso-falcon-clorinda-crecida-rio-paraguay-camiones-glp-desvio-encarnacion']
MAS=['2026-12-21-avenida-artigas-obras-desvios-turno-manana-tarde-estaciones-de-servicio-cisternas',
     '2026-12-20-conacom-datos-distribuidoras-mic-petropar-informacion-sensible-competencia-combustibles',
     '2026-12-20-huellas-a-salvo-mascotas-perdidas-inundacion-paraguay-pagina-gratuita-reencuentro']
PEND=[i for i in [DEST]+TAMBIEN+MAS if N[i]['estado']!='publicada']
if PEND: print('OJO, todavia en borrador:',PEND)

# 1) encabezado
h=h.replace('<title>La Estación del Futuro · N° 21</title>','<title>La Estación del Futuro · N° 22</title>')
assert 'NEWSLETTER · N° 21 · DOMINGO 20 DE DICIEMBRE 2026' in h
h=h.replace('NEWSLETTER · N° 21 · DOMINGO 20 DE DICIEMBRE 2026','NEWSLETTER · N° 22 · MARTES 22 DE DICIEMBRE 2026')
h=sub1(r'(?<=<div style="display:none;max-height:0;overflow:hidden">).*?(?=</div>)',
 'El pronóstico oficial deja el río Paraguay al ras del borde de la Costanera: 9,95 m contra unos 9,90. Qué pasó en 1983 y qué verificar si tu estación está cerca del río.',h)
h=sub1(r'(?<=<p style="margin:0 0 6px 0;font-size:16px;line-height:1.55">).*?(?=</p></td></tr>)',
 'La Costanera de Asunción se construyó a cota 64: unos 9,90&nbsp;m en la escala del puerto, menos de un metro por encima del récord de 1983. El pronóstico hidrológico oficial para el 28 de diciembre es de 9,95&nbsp;m, con un rango de 9,57 a 10,83&nbsp;m. Aun el escenario más bajo supera el récord. Esta edición es para el operador que tiene la estación cerca del río: qué cota verificar, qué revisar en tanques y tableros, y por qué hay que hablar hoy con la distribuidora por los pedidos de fin de año. Además: Petropar frena su combustible de aviación, el cierre de Puerto Falcón y las obras en la Avenida Artigas.',h)
B=[('🌊','La Costanera:','cota 64, unos <b>9,90 m</b> en la escala del puerto. El récord de 1983 es 9,01 m.'),
   ('📈','El pronóstico:','<b>9,95 m</b> en Asunción para el 28/12 (rango de 9,57 a 10,83). El 21/12 marcó 8,50 m.'),
   ('📍','Otras ciudades:','Concepción 9,30 m (pronóstico 9,79) y Alberdi 9,10 m (pronóstico 10,53). <b>Verificá la cota de tu terreno</b> contra el récord y el pronóstico.'),
   ('🛳️','Puertos:','desde 9 m algunos quedarían restringidos, según los armadores fluviales. Hablá hoy con tu distribuidora por los pedidos del 24 al 31.'),
   ('🔧','En la estación:','tanques casi vacíos en zona que se inunda pueden flotar; tapas, cámaras y <b>agua de fondo</b> todos los días; cortá la energía antes de que el agua llegue a tableros.'),
   ('🚛','Puerto Falcón:','cerrado desde el lunes 21; el desvío es por el puente Encarnación–Posadas.'),
   ('✈️','Petropar Aviación:','la compra de Jet A-1 por USD 22,8 millones quedó desierta y canceló los equipos de laboratorio (G. 3.297 millones).'),
   ('🚧','Avenida Artigas:','obras desde el 21/12; la salida de Asunción se desvía por Gral. Roa y Santísimo Sacramento, con un carril a la tarde.')]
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
assert 'utm_campaign=n21' in h
h=h.replace('utm_campaign=n21','utm_campaign='+UTM)
assert 'Hasta mañana,' in h; h=h.replace('Hasta mañana,','Hasta el jueves,')
open(R+'site/newsletter-n22-2212.html','w',encoding='utf-8').write(h)
print('ok', len(h),'bytes')

# 7) variante "sumate" para las listas que todavia no estan inscriptas (pedido de Diego 19/11)
CTA='https://energiaslatam.com/newsletter?utm_source=newsletter&amp;utm_medium=email&amp;utm_campaign=n22sumate'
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
open(R+'site/newsletter-n22-2212-sumate.html','w',encoding='utf-8').write(s)
print('ok sumate', len(s),'bytes')
