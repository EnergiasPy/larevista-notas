# Newsletter N° 17 (jueves 10/12/2026). Toma el N° 16 como molde.
# los bloques de anunciantes quedan exactamente igual.
# Uso: python3 herramientas/newsletter_n15.py   (desde la raiz del repo)
import json, re, html
R='/home/claude/larevista-notas/'
h=open(R+'site/newsletter-n16-0712.html',encoding='utf-8').read()
N={x['id']:x for x in json.load(open(R+'notas.json',encoding='utf-8'))}
UTM='n17'; NB=' '
def url(i): return f'https://energiaslatam.com/n/{i}?utm_source=newsletter&amp;utm_medium=email&amp;utm_campaign={UTM}'
def img(i,n=1): return f'https://raw.githubusercontent.com/EnergiasPy/larevista-notas/main/img/{i}-{n}.jpg'
def esc(t): return html.escape(t,quote=False).replace(' %',NB+'%')
def sub1(pat,rep,s,flags=re.S):
    out,n=re.subn(pat,lambda m:rep,s,count=1,flags=flags)
    assert n==1, 'no encontre: '+pat[:60]
    return out

DEST='2026-12-10-temporal-hospitales-generadores-combustible-quien-autoriza-carga-sin-sistema'
TAMBIEN=['2026-12-09-temporal-cortes-de-luz-estaciones-agua-en-tanques-que-revisar',
         '2026-12-08-ueno-bank-bcp-primera-adjudicacion-10-entidades-que-cambia-estaciones',
         '2026-12-08-biodiesel-b100-embarcaciones-villeta-primera-carga-resolucion-mic']
MAS=['2026-12-07-brasil-subsidio-diesel-vence-diciembre-estaciones-frontera',
     '2026-12-07-que-hay-debajo-de-una-estacion-de-servicio',
     '2026-12-06-cuanto-cuesta-abrir-estacion-servicio-paraguay-presupuesto']
PEND=[i for i in [DEST]+TAMBIEN+MAS if N[i]['estado']!='publicada']
if PEND: print('OJO, todavia en borrador:',PEND)

# 1) encabezado
h=h.replace('<title>La Estación del Futuro · N° 16</title>','<title>La Estación del Futuro · N° 17</title>')
assert 'NEWSLETTER · N° 16 · LUNES 7 DE DICIEMBRE 2026' in h
h=h.replace('NEWSLETTER · N° 16 · LUNES 7 DE DICIEMBRE 2026','NEWSLETTER · N° 17 · JUEVES 10 DE DICIEMBRE 2026')
h=sub1(r'(?<=<div style="display:none;max-height:0;overflow:hidden">).*?(?=</div>)',
 'Un hospital necesitó 150 litros de combustible por hora y no pudo cargar por su sistema habitual. Qué revisar tras el temporal, ueno y el B100 para barcos.',h)
h=sub1(r'(?<=<p style="margin:0 0 6px 0;font-size:16px;line-height:1.55">).*?(?=</p></td></tr>)',
 'Semana movida. El temporal del martes dejó sin luz a cerca del 80 % de Asunción y Central, y mostró algo que le importa a toda estación: el Hospital Acosta Ñu necesitó 150 litros de combustible por hora para sus generadores y no pudo cargar por su sistema habitual. Combustible había; falló el canal para autorizar la carga. Además: qué revisar antes de volver a vender, la primera adjudicación de ueno y el biodiésel puro para barcos.',h)

# 2) lo mas importante en 30 segundos
B=[('🏥','150 litros por hora:','es lo que consumieron los seis generadores del Acosta Ñu tras el corte. El hospital compró en efectivo porque su sistema de carga no funcionaba. <b>¿Quién autoriza el despacho en tu estación cuando cae el sistema?</b>'),
   ('⛈️','Después del temporal:','medí agua en cada tanque antes de vender. Si el agua llegó a tableros, surtidores, bombas o cámaras, <b>no energices</b> hasta una revisión calificada.'),
   ('🏦','Ueno:','el BCP adjudicó a <b>10 entidades</b> activos por G. 1.343.022 millones. Tienen <b>3 días</b> para contactar a cada ahorrista, desde que se completa la transferencia.'),
   ('📅','Hoy jueves:','se abren los sobres de la <b>segunda adjudicación</b> de ueno. Los contratos se firman hasta el martes 15.'),
   ('🛳️','B100 para barcos:','la Resolución N° 0908 del MIC habilita el biodiésel puro solo para embarcaciones. En el surtidor no cambia nada: lo que llega en enero es el <b>B8</b>.'),
   ('🇧🇷','Brasil:','la subvención de <b>R$ 2,12 por litro</b> de diésel vence a fin de mes, la misma semana que el ISC en cero de Paraguay.'),
   ('🧾','Faltan 21 días:','el 31 vence el ISC en cero del gasoil. El 1 de enero vuelven unos <b>G. 680 por litro</b>, si no hay prórroga.')]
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
assert 'utm_campaign=n16' in h
h=h.replace('utm_campaign=n16','utm_campaign='+UTM)
assert 'Hasta el jueves,' in h; h=h.replace('Hasta el jueves,','Hasta el sábado,')
open(R+'site/newsletter-n17-1012.html','w',encoding='utf-8').write(h)
print('ok', len(h),'bytes')

# 7) variante "sumate" para las listas que todavia no estan inscriptas (pedido de Diego 19/11)
CTA='https://energiaslatam.com/newsletter?utm_source=newsletter&amp;utm_medium=email&amp;utm_campaign=n17sumate'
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
open(R+'site/newsletter-n17-1012-sumate.html','w',encoding='utf-8').write(s)
print('ok sumate', len(s),'bytes')
