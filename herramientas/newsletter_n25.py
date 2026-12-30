# Newsletter N° 25, edición de fin de año (jueves 31/12/2026). Toma el N° 24 como molde; anunciantes igual.
import json, re, html
R='/home/claude/larevista-notas/'
h=open(R+'site/newsletter-n24-2812.html',encoding='utf-8').read()
N={x['id']:x for x in json.load(open(R+'notas.json',encoding='utf-8'))}
UTM='n25'; NB=' '
def url(i): return f'https://energiaslatam.com/n/{i}?utm_source=newsletter&amp;utm_medium=email&amp;utm_campaign={UTM}'
def img(i,n=1): return f'https://raw.githubusercontent.com/EnergiasPy/larevista-notas/main/img/{i}-{n}.jpg'
def esc(t): return html.escape(t,quote=False).replace(' %',NB+'%')
def sub1(pat,rep,s,flags=re.S):
    out,n=re.subn(pat,lambda m:rep,s,count=1,flags=flags)
    assert n==1, 'no encontre: '+pat[:60]
    return out

DEST='2026-12-29-gasoil-biodiesel-8-por-ciento-1-enero-vence-isc-diesel-que-cambia-estacion'
TAMBIEN=['2026-12-30-mic-cambia-especificacion-e85-etanol-51-83-por-ciento-resolucion-1017-flex-fuel-estaciones',
         '2026-12-30-50-embarcaciones-paraguayas-demoradas-puente-chaco-corrientes-cierre-parana-contenedores-villeta',
         '2026-12-29-habra-desabastecimiento-combustible-paraguay-petropar-muelles-villa-elisa-stock-crecida']
MAS=['2026-12-30-ecuador-falta-gasolina-quito-estaciones-sin-combustible-refineria-esmeraldas-el-nino-paraguay',
     '2026-12-29-colombia-gasolina-iva-19-por-ciento-1-enero-estaciones-venderan-menos-paraguay-isc',
     [k for k in N if k.startswith('2026-12-28') and N[k]['pais']=='br'][0],
     [k for k in N if k.startswith('2026-12-28') and 'remanso' in k][0]]
# el mail sale el jueves 31: 'Desde el viernes' pasa a 'Desde mañana'
N[DEST]=dict(N[DEST],titulo=N[DEST]['titulo'].replace('Desde el viernes','Desde mañana'))
PEND=[i for i in [DEST]+TAMBIEN+MAS if N[i]['estado']!='publicada']
assert not PEND, PEND

# 1) encabezado
h=h.replace('<title>La Estación del Futuro · N° 24</title>','<title>La Estación del Futuro · N° 25</title>')
assert 'NEWSLETTER · N° 24 · LUNES 28 DE DICIEMBRE 2026' in h
h=h.replace('NEWSLETTER · N° 24 · LUNES 28 DE DICIEMBRE 2026','NEWSLETTER · N° 25 · JUEVES 31 DE DICIEMBRE 2026 · EDICIÓN DE FIN DE AÑO')
h=sub1(r'(?<=<div style="display:none;max-height:0;overflow:hidden">).*?(?=</div>)',
 'Gracias por este año. Mañana el gasoil pasa a llevar 8 % de biodiésel y hoy vence el ISC 0 % del diésel: lo que tenés que saber antes del brindis.',h)
h=sub1(r'(?<=<p style="margin:0 0 6px 0;font-size:16px;line-height:1.55">).*?(?=</p></td></tr>)',
 '<b>Gracias por leernos en 2026.</b> A quienes abren la estación todos los días, a quienes traen el combustible por el río y por la ruta, y a quienes nos escriben con datos, correcciones y primicias: esta revista existe porque el sector la lee.</p><p style="margin:12px 0 6px 0;font-size:16px;line-height:1.55">El 2027 arranca con cambios desde el primer día. Mañana el gasoil pasa a llevar 8&nbsp;% de biodiésel y hoy vence el impuesto en cero del diésel común. Mientras tanto, el río sigue en niveles récord y el paso del Paraná volvió a cerrarse. En esta edición, lo que conviene saber antes del brindis. Volvemos el lunes 4 de enero, con toda la energía.',h)
B=[('⛽','Mañana, 1 de enero:','el gasoil pasa a llevar <b>8 % de biodiésel</b> en todo el país.'),
   ('🗓️','Hoy, 31:','vence el ISC en 0 % del diésel común, unos <b>G. 680 por litro</b>. Al cierre de esta edición no había prórroga anunciada.'),
   ('🧪','Primicia:','el MIC cambió la fórmula del E-85. Ahora puede llevar entre <b>51 % y 83 %</b> de etanol.'),
   ('🚫','Paraná:','el paso bajo el puente Chaco–Corrientes reabrió unas horas el martes y volvió a cerrarse. Sin fecha de reapertura.'),
   ('🛳️','En espera:','unas <b>50 embarcaciones</b>, la mayoría paraguayas, según los armadores.'),
   ('🛢️','Stock:','Petropar dice tener combustible para <b>dos o tres meses</b>. Tiene barcazas cargadas esperando cruzar.'),
   ('🌎','Región:','Ecuador lleva tres días sin gasolina en Quito y Colombia sube mañana el IVA de la gasolina a 19 %.'),
   ('📞','Antes del feriado:','medí los tanques y confirmá con tu distribuidora el precio y las entregas del 1 y el 2 de enero.')]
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
assert 'utm_campaign=n24' in h
h=h.replace('utm_campaign=n24','utm_campaign='+UTM)
D0='Hasta la próxima,<br><b>Equipo de La Estación del Futuro</b>'; assert h.count(D0)==1; h=h.replace(D0,'Que el 2027 te encuentre con los tanques llenos, la playa en movimiento y la gente que querés cerca. ¡Feliz año nuevo!<br><br>Nos leemos el lunes 4 de enero,<br><b>El equipo de Energías LATAM</b>')
open(R+'site/newsletter-n25-3112.html','w',encoding='utf-8').write(h)
print('ok', len(h),'bytes')

# 7) variante "sumate" para las listas que todavia no estan inscriptas (pedido de Diego 19/11)
CTA='https://energiaslatam.com/newsletter?utm_source=newsletter&amp;utm_medium=email&amp;utm_campaign=n25sumate'
caja=('\n<div style="margin:16px 0 4px 0;padding:18px 20px;background:#EAF6EA;border-left:4px solid #3A963E;border-radius:4px;font-family:Arial,Helvetica,sans-serif">\n'
 '<div style="font-size:18px;font-weight:bold;color:#0F213D;line-height:1.3">Sumate y no te lo pierdas</div>\n'
 '<div style="margin-top:8px;font-size:14px;line-height:1.55;color:#33475B">Esta es una edición de La Estación del Futuro, el newsletter del sector de combustibles y estaciones de servicio. Si querés recibirlo gratis cada lunes y viernes, anotate con un clic.</div>\n'
 f'<a href="{CTA}" style="display:inline-block;margin-top:14px;background:#3A963E;color:#ffffff;text-decoration:none;font-weight:bold;font-size:15px;padding:12px 22px;border-radius:4px">Quiero recibirlo gratis</a>\n</div>')
s=h
ancla='</p></td></tr>\n<tr><td style="padding:4px 28px 18px 28px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border-top:1px solid #E3E8EE'
assert s.count(ancla)==1
s=s.replace(ancla,'</p>'+caja+ancla[4:])
desp='<tr><td style="padding:0 28px 26px 28px;font-size:15px;line-height:1.5">Que el 2027 te encuentre'
assert s.count(desp)==1
s=s.replace(desp,'<tr><td style="padding:0 28px 22px 28px">'+caja.replace('margin:16px 0 4px 0','margin:0')+'</td></tr>\n'+desp)
pie='Recibís este mail porque te inscribiste en Energías Paraguay o en energiaslatam.com.'
assert s.count(pie)==1
s=s.replace(pie,'Recibís este mail porque tu contacto forma parte de la comunidad de Energías Paraguay.')
open(R+'site/newsletter-n25-3112-sumate.html','w',encoding='utf-8').write(s)
print('ok sumate', len(s),'bytes')
