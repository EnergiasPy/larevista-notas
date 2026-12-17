# Newsletter N° 20 (jueves 17/12/2026). Toma el N° 19 como molde.
# los bloques de anunciantes quedan exactamente igual.
# Uso: python3 herramientas/newsletter_n15.py   (desde la raiz del repo)
import json, re, html
R='/home/claude/larevista-notas/'
h=open(R+'site/newsletter-n19-1412.html',encoding='utf-8').read()
N={x['id']:x for x in json.load(open(R+'notas.json',encoding='utf-8'))}
UTM='n20'; NB=' '
def url(i): return f'https://energiaslatam.com/n/{i}?utm_source=newsletter&amp;utm_medium=email&amp;utm_campaign={UTM}'
def img(i,n=1): return f'https://raw.githubusercontent.com/EnergiasPy/larevista-notas/main/img/{i}-{n}.jpg'
def esc(t): return html.escape(t,quote=False).replace(' %',NB+'%')
def sub1(pat,rep,s,flags=re.S):
    out,n=re.subn(pat,lambda m:rep,s,count=1,flags=flags)
    assert n==1, 'no encontre: '+pat[:60]
    return out

DEST='2026-12-17-petrosur-lista-precios-sugeridos-gasoil-8685-observatorio-mic-9490-diferencia'
TAMBIEN=['2026-12-17-tormentas-viernes-18-sabado-19-paraguay-dmh-que-preparar-estacion-de-servicio',
         '2026-12-17-argentina-es-ley-biocombustibles-etanol-15-biodiesel-10-que-cambia-estaciones',
         '2026-12-16-autos-electricos-paraguay-2026-importacion-cadam-puntos-de-carga-estaciones']
MAS=['2026-12-16-ueno-bank-consulta-bcp-a-que-banco-paso-mi-cuenta-transferencia-ahorristas',
     '2026-12-15-rio-paraguay-crecida-asuncion-8-metros-estaciones-de-servicio-tanques-flotacion',
     '2026-12-14-py08-cortada-jejui-desvio-py22-san-pablo-camiones-pesados-cisternas',
     '2026-12-15-precio-diesel-bolivia-hoy-bs-17-67-quinto-cambio-abastecimiento-surtidores']
PEND=[i for i in [DEST]+TAMBIEN+MAS if N[i]['estado']!='publicada']
if PEND: print('OJO, todavia en borrador:',PEND)

# 1) encabezado
h=h.replace('<title>La Estación del Futuro · N° 19</title>','<title>La Estación del Futuro · N° 20</title>')
assert 'NEWSLETTER · N° 19 · LUNES 14 DE DICIEMBRE 2026' in h
h=h.replace('NEWSLETTER · N° 19 · LUNES 14 DE DICIEMBRE 2026','NEWSLETTER · N° 20 · JUEVES 17 DE DICIEMBRE 2026')
h=sub1(r'(?<=<div style="display:none;max-height:0;overflow:hidden">).*?(?=</div>)',
 'Petrosur mandó su lista de precios: gasoil a G. 8.685, pero el observatorio del MIC lo muestra a G. 9.490. Además: tormentas el viernes y el sábado, y Argentina ya tiene nueva ley de biocombustibles.',h)
h=sub1(r'(?<=<p style="margin:0 0 6px 0;font-size:16px;line-height:1.55">).*?(?=</p></td></tr>)',
 'Petrosur reclamó por nuestro panel de precios y mandó su lista de precios sugeridos: gasoil tipo III a G.&nbsp;8.685, cuando el observatorio del MIC lo muestra a G.&nbsp;9.490. Son G.&nbsp;805 por litro de diferencia, y una pregunta de fondo: cuándo se actualiza el dato oficial. Además, la DMH anuncia tormentas desde la tarde del viernes 18, con 50 a 100 mm de lluvia y ráfagas de 90 km/h, y Argentina sancionó su nueva ley de biocombustibles: 15&nbsp;% de etanol y 10&nbsp;% de biodiésel en un año.',h)

# 2) lo mas importante en 30 segundos
B=[('⛽','Petrosur y el MIC:','la lista de la empresa dice gasoil tipo III a <b>G. 8.685</b> (Asunción y 50 km, desde el 2/12); el observatorio del MIC lo muestra a <b>G. 9.490</b>. G. 805 por litro de diferencia.'),
   ('🏛️','El observatorio:','publica promedios que declaran las distribuidoras, sin fecha por dato. Corregimos nuestro panel: ya no señala a un «más caro» cuando seis emblemas empatan.'),
   ('⛈️','Tormentas el viernes y el sábado:','la DMH prevé <b>50 a 100 mm</b> de lluvia y ráfagas de <b>90 km/h</b> desde la tarde del viernes 18. Son estimaciones iniciales y pueden cambiar.'),
   ('🔧','Antes del viernes:','generador probado y con gasoil, descarga adelantada sin vaciar los tanques, chapas y carteles firmes, y tapas herméticas que cierren bien.'),
   ('🇦🇷','Argentina:','es ley el nuevo régimen de biocombustibles: <b>15 %</b> de etanol en naftas y <b>10 %</b> de biodiésel en gasoil a los 12 meses. El «quinto surtidor» es opcional. En Paraguay no cambia nada.'),
   ('⚡','Autos eléctricos:','en diez meses de 2026 entraron unos <b>1.600 eléctricos puros</b>, casi el doble que en todo 2025. Hoy cargan en casas, shoppings y agencias; en la estación, casi nadie.'),
   ('🌊','El río Paraguay:','proyección de <b>8,20 m</b> en Asunción a fin de mes. Con la napa alta, un tanque casi vacío puede flotar: medí agua todos los días.'),
   ('🏦','Ueno:','el BCP habilitó una consulta en su web para saber a qué banco pasó tu cuenta. Nadie te va a pedir claves.'),
   ('📅','Faltan 14 días:','el 31 vence el ISC en cero del gasoil. El 1 de enero vuelven unos <b>G. 680 por litro</b>, si no hay prórroga.')]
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
assert 'utm_campaign=n19' in h
h=h.replace('utm_campaign=n19','utm_campaign='+UTM)
assert 'Hasta el jueves,' in h; h=h.replace('Hasta el jueves,','Hasta el sábado,')
open(R+'site/newsletter-n20-1712.html','w',encoding='utf-8').write(h)
print('ok', len(h),'bytes')

# 7) variante "sumate" para las listas que todavia no estan inscriptas (pedido de Diego 19/11)
CTA='https://energiaslatam.com/newsletter?utm_source=newsletter&amp;utm_medium=email&amp;utm_campaign=n20sumate'
caja=('\n<div style="margin:16px 0 4px 0;padding:18px 20px;background:#EAF6EA;border-left:4px solid #3A963E;border-radius:4px;font-family:Arial,Helvetica,sans-serif">\n'
 '<div style="font-size:18px;font-weight:bold;color:#0F213D;line-height:1.3">Sumate y no te lo pierdas</div>\n'
 '<div style="margin-top:8px;font-size:14px;line-height:1.55;color:#33475B">Esta es una edición de La Estación del Futuro, el newsletter del sector de combustibles y estaciones de servicio. Si querés recibirlo gratis cada lunes, jueves y sábado, anotate con un clic.</div>\n'
 f'<a href="{CTA}" style="display:inline-block;margin-top:14px;background:#3A963E;color:#ffffff;text-decoration:none;font-weight:bold;font-size:15px;padding:12px 22px;border-radius:4px">Quiero recibirlo gratis</a>\n</div>')
s=h
ancla='</p></td></tr>\n<tr><td style="padding:4px 28px 18px 28px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border-top:1px solid #E3E8EE'
assert s.count(ancla)==1
s=s.replace(ancla,'</p>'+caja+ancla[4:])
desp='<tr><td style="padding:0 28px 26px 28px;font-size:15px;line-height:1.5">Hasta el sábado,'
assert s.count(desp)==1
s=s.replace(desp,'<tr><td style="padding:0 28px 22px 28px">'+caja.replace('margin:16px 0 4px 0','margin:0')+'</td></tr>\n'+desp)
pie='Recibís este mail porque te inscribiste en Energías Paraguay o en energiaslatam.com.'
assert s.count(pie)==1
s=s.replace(pie,'Recibís este mail porque tu contacto forma parte de la comunidad de Energías Paraguay.')
open(R+'site/newsletter-n20-1712-sumate.html','w',encoding='utf-8').write(s)
print('ok sumate', len(s),'bytes')
