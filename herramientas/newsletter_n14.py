# Newsletter N° 14 (jueves 03/12/2026). Toma el N° 13 como molde.
# los bloques de anunciantes quedan exactamente igual.
# Uso: python3 herramientas/newsletter_n14.py   (desde la raiz del repo)
import json, re, html
R='/home/claude/larevista-notas/'
h=open(R+'site/newsletter-n13-3011.html',encoding='utf-8').read()
N={x['id']:x for x in json.load(open(R+'notas.json',encoding='utf-8'))}
UTM='n14'; NB=' '
def url(i): return f'https://energiaslatam.com/n/{i}?utm_source=newsletter&amp;utm_medium=email&amp;utm_campaign={UTM}'
def img(i,n=1): return f'https://raw.githubusercontent.com/EnergiasPy/larevista-notas/main/img/{i}-{n}.jpg'
def esc(t): return html.escape(t,quote=False).replace(' %',NB+'%')
def sub1(pat,rep,s,flags=re.S):
    out,n=re.subn(pat,lambda m:rep,s,count=1,flags=flags)
    assert n==1, 'no encontre: '+pat[:60]
    return out

DEST='2026-12-01-raizen-se-va-paraguay-shell-invira-accionistas-locales'
TAMBIEN=['2026-12-03-isc-diesel-cero-decreto-7298-salto-enero',
         '2026-12-02-petropar-ueno-convenio-55-millones-reintegros',
         '2026-12-02-precio-diesel-paraguay-shell-brecha-petropar-camioneros']
MAS=['2026-11-30-caacupe-70-horas-sin-cisternas-ruta-2-stock-estaciones',
     '2026-12-01-que-vence-en-diciembre-isc-biodiesel-caacupe-estaciones-paraguay',
     '2026-11-30-represas-corpus-christi-itati-ita-cora-paraguay-argentina']
PEND=[i for i in [DEST]+TAMBIEN+MAS if N[i]['estado']!='publicada']
if PEND: print('OJO, todavia en borrador:',PEND)

# 1) encabezado
h=h.replace('<title>La Estación del Futuro · N° 13</title>','<title>La Estación del Futuro · N° 14</title>')
assert 'NEWSLETTER · N° 13 · LUNES 30 DE NOVIEMBRE 2026' in h
h=h.replace('NEWSLETTER · N° 13 · LUNES 30 DE NOVIEMBRE 2026','NEWSLETTER · N° 14 · JUEVES 3 DE DICIEMBRE 2026')
h=sub1(r'(?<=<div style="display:none;max-height:0;overflow:hidden">).*?(?=</div>)',
 'Raízen vendió lo que le quedaba de Shell Paraguay: la licencia de la marca queda 100 % en manos paraguayas. Y el ISC del gasoil está en cero hasta el 31.',h)
h=sub1(r'(?<=<p style="margin:0 0 6px 0;font-size:16px;line-height:1.55">).*?(?=</p></td></tr>)',
 'Tres días que cambiaron el mapa. El segundo emblema del país cambió de dueño: Raízen vendió el 27,4&nbsp;% que le quedaba por USD 60 millones y la licencia de Shell en Paraguay pasa a estar 100&nbsp;% en manos paraguayas. El diésel bajó G. 300 y Shell igualó a Petropar el mismo día. Y apareció el dato que explica las dos rebajas: un decreto del 1 de diciembre dejó el ISC del gasoil en cero hasta el 31, lo que significa que el 1 de enero vuelven unos G. 680 por litro de golpe. Abajo, todo eso y el stock que hay que tener armado antes del sábado.',h)

# 2) lo mas importante en 30 segundos
B=[('🇵🇾','Raízen se fue de Paraguay:','vendió por <b>USD 60 millones</b> el <b>27,4&nbsp;%</b> que todavía tenía. Compraron <b>Miguel Ángel y Luis Ortega Echeverría</b>, que ya eran socios. La licencia de la marca Shell en el país, en manos de <b>Invira</b>, queda <b>100&nbsp;% en manos paraguayas</b>, con Néstor Visendaz como CEO y los mismos estándares de la marca.'),
   ('🧾','El dato de la semana:','el <b>Decreto N° 7298</b>, del 1 de diciembre, dejó el ISC del gasoil tipo III en <b>0&nbsp;%</b> hasta el <b>31 de diciembre</b>. No es medio impuesto: es cero.'),
   ('📅','Lo que eso te deja en enero:','si no se prorroga, el 1 de enero vuelven <b>unos G. 680 por litro</b>, de un día para el otro. Es el doble del escalón que se venía comentando. El <b>stock del 31</b> es la decisión del mes.'),
   ('⛽','El diésel bajó G. 300:','el Porã quedó en <b>G. 8.685</b> y el Mbarete en <b>G. 11.095</b>. Las naftas no se tocaron.'),
   ('🤝','Y Shell igualó el mismo día:','su Evolux Diésel quedó también en <b>G. 8.685</b>, confirmado por la empresa. En noviembre la brecha tardó días en cerrarse y nunca llegó a cero.'),
   ('🏦','Petropar y ueno:','el convenio del 31 de marzo obligaba a la estatal a mantener <b>USD 55 millones</b> en el banco —un CDA de USD 30 millones a 541 días más USD 25 millones de saldo promedio— como condición para los reintegros. Al caer, quedaron adentro <b>USD 46 millones</b>.'),
   ('🚧','Antes del sábado:','del <b>sábado 5 a las 12:00 al martes 8 a las 10:00</b> no entran camiones de combustible entre el km 15 y el km 86,5 de la Ruta 2. Son <b>70 horas</b>: la última entrega cómoda es <b>mañana viernes</b>.')]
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
assert 'utm_campaign=n13' in h
h=h.replace('utm_campaign=n13','utm_campaign='+UTM)
assert 'Hasta el jueves,' in h; h=h.replace('Hasta el jueves,','Hasta el sábado,')
open(R+'site/newsletter-n14-0312.html','w',encoding='utf-8').write(h)
print('ok', len(h),'bytes')

# 7) variante "sumate" para las listas que todavia no estan inscriptas (pedido de Diego 19/11)
CTA='https://energiaslatam.com/newsletter?utm_source=newsletter&amp;utm_medium=email&amp;utm_campaign=n14sumate'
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
open(R+'site/newsletter-n14-0312-sumate.html','w',encoding='utf-8').write(s)
print('ok sumate', len(s),'bytes')
