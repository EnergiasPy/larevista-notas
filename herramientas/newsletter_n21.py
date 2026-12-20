# Newsletter N° 21 (domingo 20/12/2026; iba el sábado 19 y se corrió). Toma el N° 20 como molde.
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

DEST='2026-12-19-tormenta-ande-repuso-85-por-ciento-red-dmh-142-mm-aeropuerto-estaciones-de-servicio'
TAMBIEN=['2026-12-19-tormenta-asuncion-central-raudales-luque-limpio-muerto-nemby-agua-en-la-playa-estacion-de-servicio',
         '2026-12-19-buenos-aires-ley-estaciones-de-servicio-informar-aumentos-nafta-24-horas-multas',
         '2026-12-18-brasil-mato-grosso-do-sul-etanol-mas-barato-diesel-menos-que-paraguay-frontera-pedro-juan']
MAS=['2026-12-18-ande-codigo-rojo-tormenta-230-cuadrillas-sin-cortes-preventivos-intermitencias-estacion-de-servicio',
     '2026-12-17-petrosur-lista-precios-sugeridos-gasoil-8685-observatorio-mic-9490-diferencia',
     '2026-12-17-argentina-es-ley-biocombustibles-etanol-15-biodiesel-10-que-cambia-estaciones',
     '2026-12-14-py08-cortada-jejui-desvio-py22-san-pablo-camiones-pesados-cisternas']
PEND=[i for i in [DEST]+TAMBIEN+MAS if N[i]['estado']!='publicada']
if PEND: print('OJO, todavia en borrador:',PEND)

# 1) encabezado
h=h.replace('<title>La Estación del Futuro · N° 20</title>','<title>La Estación del Futuro · N° 21</title>')
assert 'NEWSLETTER · N° 20 · JUEVES 17 DE DICIEMBRE 2026' in h
h=h.replace('NEWSLETTER · N° 20 · JUEVES 17 DE DICIEMBRE 2026','NEWSLETTER · N° 21 · DOMINGO 20 DE DICIEMBRE 2026')
h=sub1(r'(?<=<div style="display:none;max-height:0;overflow:hidden">).*?(?=</div>)',
 'La tormenta en números oficiales: 142,9 mm en el aeropuerto, 83.000 familias sin luz y el río Paraguay en 8,07 m. Qué revisar en la estación. Además: la nueva ley de precios en Buenos Aires.',h)
h=sub1(r'(?<=<p style="margin:0 0 6px 0;font-size:16px;line-height:1.55">).*?(?=</p></td></tr>)',
 'La tormenta del viernes ya tiene números oficiales. La DMH midió 142,9&nbsp;mm en el aeropuerto Silvio Pettirossi y nueve estaciones pasaron los 100&nbsp;mm. En el peor momento, la ANDE tuvo 68 alimentadores fuera de servicio y unas 83.000 familias sin luz; el sábado a la tarde ya había recuperado el 85&nbsp;% de la red primaria, pero avisa que puede haber cortes nuevos. Y el río Paraguay subió 37&nbsp;cm en un día: está en 8,07&nbsp;m en Asunción, nivel de desastre, con la ANNP estimando unos 9&nbsp;m hacia fin de año. Esta edición es para el operador que tiene que seguir abriendo: generador, agua en los tanques y estaciones cerca del río. Además, la ley bonaerense que obliga a las estaciones a informar cada cambio de precio en 24 horas.',h)

# 2) lo mas importante en 30 segundos
B=[('🌧️','Cuánto llovió:','la DMH midió <b>142,9 mm</b> en el aeropuerto Silvio Pettirossi; Concepción, 158,3. Nueve estaciones pasaron los 100 mm.'),
   ('⚡','La luz:','68 de 312 alimentadores fuera de servicio y <b>83.000 familias sin luz</b> en el pico. El sábado a las 13:45, 85 % de la red primaria recuperada. Félix Sosa avisa que <b>puede haber cortes nuevos</b>.'),
   ('🌊','El río Paraguay:','<b>8,07 m</b> en Asunción, 37 cm más en un día, nivel de desastre. La DMH proyecta 8,75 m para Navidad; el récord es 9,01 m (1983) y la ANNP estima unos 9 m hacia el 30/12.'),
   ('🛳️','Barcazas:','por ahora el río alto ayuda: navegación a plena carga y terminales operando normal. Desde 9 m, algunos puertos quedarían restringidos.'),
   ('🔋','En la estación:','generador probado y con combustible, encender por partes cuando vuelve la luz y <b>medir agua de fondo con pasta</b>. Si estás cerca del río, prever cómo proteger tanques, bocas de carga y tableros.'),
   ('🇦🇷','Buenos Aires:','es ley: las estaciones tienen <b>24 horas</b> para informar cada cambio de precio, con multas de <b>100 a 500 litros de súper</b>. No alcanza a Formosa ni a Misiones.'),
   ('🇧🇷','Frontera:','en Mato Grosso do Sul el etanol es el más barato de Brasil y el diésel S10 de Campo Grande sale <b>menos que el gasoil tipo III</b> de Asunción.'),
   ('📅','Faltan 11 días:','el 31 vence el ISC en cero del gasoil. El 1 de enero vuelven unos <b>G. 680 por litro</b>, si no hay prórroga.')]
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
assert 'Hasta el sábado,' in h; h=h.replace('Hasta el sábado,','Hasta mañana,')
open(R+'site/newsletter-n21-2012.html','w',encoding='utf-8').write(h)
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
desp='<tr><td style="padding:0 28px 26px 28px;font-size:15px;line-height:1.5">Hasta mañana,'
assert s.count(desp)==1
s=s.replace(desp,'<tr><td style="padding:0 28px 22px 28px">'+caja.replace('margin:16px 0 4px 0','margin:0')+'</td></tr>\n'+desp)
pie='Recibís este mail porque te inscribiste en Energías Paraguay o en energiaslatam.com.'
assert s.count(pie)==1
s=s.replace(pie,'Recibís este mail porque tu contacto forma parte de la comunidad de Energías Paraguay.')
open(R+'site/newsletter-n21-2012-sumate.html','w',encoding='utf-8').write(s)
print('ok sumate', len(s),'bytes')
