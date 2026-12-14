# Newsletter N° 19 (lunes 14/12/2026). Toma el N° 18 como molde.
# los bloques de anunciantes quedan exactamente igual.
# Uso: python3 herramientas/newsletter_n15.py   (desde la raiz del repo)
import json, re, html
R='/home/claude/larevista-notas/'
h=open(R+'site/newsletter-n18-1212.html',encoding='utf-8').read()
N={x['id']:x for x in json.load(open(R+'notas.json',encoding='utf-8'))}
UTM='n19'; NB=' '
def url(i): return f'https://energiaslatam.com/n/{i}?utm_source=newsletter&amp;utm_medium=email&amp;utm_campaign={UTM}'
def img(i,n=1): return f'https://raw.githubusercontent.com/EnergiasPy/larevista-notas/main/img/{i}-{n}.jpg'
def esc(t): return html.escape(t,quote=False).replace(' %',NB+'%')
def sub1(pat,rep,s,flags=re.S):
    out,n=re.subn(pat,lambda m:rep,s,count=1,flags=flags)
    assert n==1, 'no encontre: '+pat[:60]
    return out

DEST='2026-12-14-costo-del-apagon-paraguay-entre-24-y-307-millones-aper-calculo'
TAMBIEN=['2026-12-12-brasil-ley-complementaria-241-anp-notas-fiscales-postos-autorizacion',
         '2026-12-13-uruguay-estaciones-de-servicio-autos-electricos-cargadores-ute-unvenu',
         '2026-12-11-ueno-bank-segunda-licitacion-bcp-prorroga-temporal-cuando-llegan-fondos']
MAS=['2026-12-12-cuanto-costo-el-apagon-temporal-paraguay-asuncion-central-estimacion',
     '2026-12-12-etanol-paraguay-corte-suprema-inpasa-cuota-50-cana-de-azucar-biocap',
     '2026-12-11-argentina-estaciones-de-servicio-cierran-navidad-ano-nuevo-2026-horarios']
PEND=[i for i in [DEST]+TAMBIEN+MAS if N[i]['estado']!='publicada']
if PEND: print('OJO, todavia en borrador:',PEND)

# 1) encabezado
h=h.replace('<title>La Estación del Futuro · N° 18</title>','<title>La Estación del Futuro · N° 19</title>')
assert 'NEWSLETTER · N° 18 · SÁBADO 12 DE DICIEMBRE 2026' in h
h=h.replace('NEWSLETTER · N° 18 · SÁBADO 12 DE DICIEMBRE 2026','NEWSLETTER · N° 19 · LUNES 14 DE DICIEMBRE 2026')
h=sub1(r'(?<=<div style="display:none;max-height:0;overflow:hidden">).*?(?=</div>)',
 'El apagón: ¿USD 47 o 307 millones? Dos cálculos y por qué no coinciden. Además: Brasil abre las facturas de los puestos a la ANP y Uruguay discute quién cobra la carga eléctrica.',h)
h=sub1(r'(?<=<p style="margin:0 0 6px 0;font-size:16px;line-height:1.55">).*?(?=</p></td></tr>)',
 '¿Cuánto costó el apagón? El sábado estimamos entre USD 24 y 47 millones en actividad perdida en Asunción y Central. Después la APER difundió otra cifra: entre USD 156 y 307 millones. No hay número oficial y los dos cálculos miden cosas distintas: te explicamos qué incluye cada uno y qué número sirve para tu estación. En la región, Brasil obliga a los puestos a abrirle sus facturas al regulador para seguir operando, y en Uruguay los autos eléctricos ya le restan ventas a las estaciones.',h)

# 2) lo mas importante en 30 segundos
B=[('⚡','El apagón, dos cifras:','esta revista estimó <b>USD 24 a 47 millones</b> en actividad perdida; la APER, <b>USD 156 a 307 millones</b>, sin publicar el método. No hay cifra oficial.'),
   ('💡','Por qué no coinciden:','la nuestra no incluye mercadería, daños ni gasoil de generadores. Aun con toda la zona parada, la producción perdida no pasa de unos USD 96 millones.'),
   ('🔌','Sin generadores para alquilar:','consultamos a cinco empresas de 80 a 150 kVA. Solo había para la venta, y con los instaladores saturados.'),
   ('🇧🇷','Brasil:','la Ley Complementaria 241 obliga a los puestos a darle a la ANP acceso a sus facturas. Sin eso, <b>no hay autorización</b> para seguir vendiendo.'),
   ('🇺🇾','Uruguay:','se vendieron <b>23.581 autos eléctricos</b> en diez meses. El gremio de estaciones estima 1.000 empleos en riesgo y pide un margen para entrar a la carga.'),
   ('🏦','Ueno:','el BCP recibió <b>siete ofertas</b> en la segunda licitación y prevé un tercer concurso el 16 de diciembre. Sin intereses por mora hasta el 18.'),
   ('🧾','DNIT:','hoy lunes 14 vence todo lo que caía entre el 7 y el 11 de diciembre. Sin multas, si se cumple hoy.'),
   ('🇦🇷','Argentina:','las estaciones cierran de <b>22:00 a 6:00</b> en Nochebuena y en Fin de Año. Quien cruce de noche, con el tanque lleno.'),
   ('📅','Faltan 17 días:','el 31 vence el ISC en cero del gasoil. El 1 de enero vuelven unos <b>G. 680 por litro</b>, si no hay prórroga.')]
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
assert 'utm_campaign=n18' in h
h=h.replace('utm_campaign=n18','utm_campaign='+UTM)
assert 'Hasta el lunes,' in h; h=h.replace('Hasta el lunes,','Hasta el jueves,')
open(R+'site/newsletter-n19-1412.html','w',encoding='utf-8').write(h)
print('ok', len(h),'bytes')

# 7) variante "sumate" para las listas que todavia no estan inscriptas (pedido de Diego 19/11)
CTA='https://energiaslatam.com/newsletter?utm_source=newsletter&amp;utm_medium=email&amp;utm_campaign=n19sumate'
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
open(R+'site/newsletter-n19-1412-sumate.html','w',encoding='utf-8').write(s)
print('ok sumate', len(s),'bytes')
