# La Estación del Futuro · notas

Contenido de la revista de Energías Paraguay (energiasparaguay.com.py/larevista).

- `notas.json`: índice de notas. `estado`: `borrador` (solo vista previa) o `publicada` (aparece en la revista).
- `notas/<id>.html`: cuerpo de cada nota.
- `img/`: imágenes de las notas.

Flujo: la nota diaria entra como `borrador` → vista previa en
`https://energiasparaguay.com.py/larevista/#nota/<id>` → con el OK se pasa a `publicada`.

## Cambios en el servidor del 19/11/2026 (SEO)
Aplicados por Webuzo con backup `*.bak-20261119.*` en la misma carpeta:
- nota.php, notas-lib.php, sitemap-noticias.php y autor.php: iguales a los de `site/`.
- .htaccess: regla `^autor/([a-z0-9-]+)/?$ autor.php?a=$1` (ver `site/htaccess-rules.txt`).
- index.html (solo en el servidor): título de las notas termina en "· Energías LATAM" y se declara el medio (NewsMediaOrganization + WebSite).
- estaciones.html, combustible.html y newsletter.html: títulos nuevos; newsletter dice "lunes, jueves y sábado". En el servidor combustible.html, newsletter.html y sitemap.php son más nuevos que las copias de `site/`.
- sitemap.php (servidor): suma las páginas de autor.
- nota-v2.php y sitemap-noticias-v2.php: archivos de prueba, neutralizados con respuesta 404.

## Cambios en el servidor del 20/11/2026
Con backup en la misma carpeta (`*.bak-20261120*`):
- form.php y guia.php: iguales a los de `site/` (cada dato del formulario va a su columna; fecha en hora de Paraguay).
- index.html: el campo "Qué ofrece" del alta de proveedores admite hasta 320 caracteres.
- Píxel de Meta 1448149717477443 (cuenta de Energías LATAM, pedido por Paymedia) antes de `</head>` en: index.html, estaciones.html,
  combustible.html, combustible-py.html, pais.html, newsletter.html, suscripto.html, politica-editorial.html, privacidad.html,
  media-kit.html, apesa.html y autor.php. En index.html cuenta además una vista por cada cambio de sección. Sin la parte `<noscript>`.
  Una página nueva tiene que llevar el mismo bloque.
- privacidad.html: menciona el píxel de Meta (sección de datos, proveedores y cookies) y lleva fecha 20/11/2026.

## Cambios en el servidor del 26/11/2026
Con backup en la misma carpeta (`med.php.bak-20261126`):
- med.php: igual al de `site/`. Arregla el conteo de inscriptos al newsletter. El `totalSubscribers` que
  devuelve Brevo YA viene sin los dados de baja y el panel les restaba además `totalBlacklisted`: mostraba
  172 en vez de 177. Ahora los activos se cuentan contacto por contacto sobre la lista #4 y el pie aclara
  la diferencia entre contactos de la lista (182), activos (177), destinatarios de una campaña y entregados.
  La caché `datos/newsletter-cache.json` se regenera sola por el campo `v` (versión 2).
- cotiz.php, cotiz2.php y estaciones.php: iguales a los de `site/`. Suman `X-Robots-Tag: noindex` porque son
  endpoints JSON, no paginas, y Search Console los marcaba como "Rastreada: actualmente sin indexar".
  Webuzo dejo el respaldo con `~` al final del nombre (`cotiz~.php`, `cotiz2~.php`, `estaciones~.php`).
- .htaccess: dos redirecciones 301 para URLs viejas que Google sigue pidiendo, ANTES de las reglas genericas
  de `/n/` y `/autor/`, que llevan `[L]`: `/autor/redaccion-la-estacion-del-futuro` -> `/autor/redaccion` y
  `/nota.html?id=<id>` -> `/n/<id>`. Backup en `.htaccess.bak-20261126`.
- Queda en la carpeta un `med copy 1.php` del 01/11 (10 KB, copia vieja del panel) que conviene borrar.

## Cambios en el servidor del 05/12/2026
- ir.php: 25 anunciantes del newsletter + APESA como destinos medidos (slug = d). Respaldo: ir.bak-20261205.php.
- med.php: el bloque de Brevo pisaba $tot y dejaba la publicidad en 0 arriba. Respaldo: med.bak-20261205.php.
- Desde el N° 16, correr herramientas/newsletter_medir.py sobre cada newsletter antes de cargarlo en Brevo
  (o=n16 inscriptos, o=n16s Sumate/Expo). Los clics salen en el medidor, "Enlaces medidos".
- Probado: apesa, shell, aesa, cafepar, gulf y destino inválido; quedaron 5 clics "· prueba" en el medidor.

## Cambios en el servidor del 03/12/2026
- robots.txt: se saco `Disallow: /ir.php`. Backup en `robots.bak-20261203.txt` (misma carpeta).
  Motivo: Search Console avisaba "Se ha indexado aunque un archivo robots.txt la tenia bloqueada"
  por `energiaslatam.com/ir.php?d=anuncia&o=portada`, enlazada desde la nota de cocinas electricas.
  Bloquear por robots.txt impide que Google ENTRE, no que indexe: como no podia leer el archivo,
  nunca veia el `X-Robots-Tag: noindex` que `ir.php` ya manda, y lo indexaba a ciegas. Ahora entra,
  lee el noindex y lo saca. Google cachea robots.txt hasta 24 h, asi que el efecto no es inmediato.
- No se toco `ir.php`: ya manda el noindex en el camino valido, que es el unico que Google pide.
- Verificado el mismo dia: robots.txt nuevo en vivo, `/sitemap.xml` y `/sitemap-noticias.xml` 200,
  `/ir.php` sigue redirigiendo, `/n/` y `/autor/redaccion-la-estacion-del-futuro` ya redirigian.

## Cambios en el servidor del 27/11/2026
Banner propio "Tu publicidad acá" debajo de la nota del día, en la portada:
- portada-v2.js: igual al de `site/`. Trae el CSS y el marcado del banner (clase `pv-anuncia`).
  Respaldo automático de Webuzo con `~` al final del nombre.
- ir.php: igual al de `site/`. Suma el destino `anuncia`, que redirige a WhatsApp con un mensaje
  predefinido y deja el clic contado en med.php ("Enlaces medidos"). Respaldo con `~`.
- index.html: única diferencia, `portada-v2.js?v=15` -> `?v=16`. Hay que subir la versión cada vez
  que se toque portada-v2.js, porque el servidor lo cachea una semana (max-age=604800).
  Backup en `index.bak-20261127.html`.
- index.html NO está en el repo: vive solo en el servidor.
