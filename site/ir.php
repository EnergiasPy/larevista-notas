<?php
/* Enlaces medidos · energiaslatam.com
   /ir.php?d=<destino>&o=<origen>  → cuenta el clic y redirige al destino (solo destinos de la lista)
   /ir.php?ver                     → lleva al medidor (med.php, con contraseña), que muestra estos clics
   No guarda IP ni datos personales: fecha, destino, origen y tipo de dispositivo. */
$DEST = [
  'gulf' => 'https://energiaslatam.com/n/2026-10-30-gulf-lanzamiento-paraguay', // registro cerrado el 31/10: lleva a la nota
  'gulf-nota' => 'https://energiaslatam.com/n/2026-10-30-gulf-lanzamiento-paraguay',
  // banner propio "Tu publicidad acá" de la portada (27/11/2026)
  'anuncia' => 'https://wa.me/595984040224?text=' . rawurlencode('Hola, quiero anunciar en Energías LATAM.'),
  // anunciantes del newsletter y APESA (05/12/2026): el newsletter enlaza por acá para medir clics por anunciante
  'apesa' => 'https://energiaslatam.com/apesa.html',
  'shell' => 'https://www.shell.com.py',
  'nextar' => 'https://www.nextar.com.py',
  'aryes' => 'https://www.aryesparaguay.com.py',
  'arpec' => 'https://arpec-group.com/paraguay',
  'aesa' => 'https://aesa.com.py',
  'bancard' => 'https://www.bancard.com.py',
  'diesa' => 'https://www.diesa.com.py/marcas/wayne/',
  'mgpro' => 'https://www.pantallasled.com.py/',
  'petroaco' => 'https://petroacosaojoao.com.br',
  'steinmaq' => 'https://www.instagram.com/steinmaqsa/',
  'minibank' => 'https://www.instagram.com/minibankarg/',
  'deconews' => 'https://www.deconews.com.ar',
  'topeurbano' => 'https://topeurbano.com',
  'guerra' => 'https://www.instagram.com/guerra.py/',
  'automotor' => 'https://www.automotor.com.py',
  'indega' => 'https://www.indega.com.py',
  'lumicorp' => 'https://www.lumicorp.com.py',
  'rma' => 'https://www.instagram.com/rma.py/',
  'cabipal' => 'https://cabipalmetalmek.com.py/',
  'nestle' => 'https://www.nestle.com.py',
  'cocacola' => 'https://www.coca-cola.com/py/es',
  'petropar' => 'https://www.petropar.gov.py',
  'cervepar' => 'https://www.cervepar.com.py',
  'cafepar' => 'https://www.cafepar.com.py',
  'dioverti' => 'https://www.instagram.com/dioverti_catering/',
];
$dir = __DIR__ . '/datos';
if (!is_dir($dir)) { @mkdir($dir, 0750); @file_put_contents($dir . '/.htaccess', "Require all denied\nDeny from all\n"); }
$log = $dir . '/clics.csv';

if (isset($_GET['ver'])) { header('Location: /med.php', true, 303); exit; } // el resumen ahora está en el medidor, con contraseña

$d = isset($_GET['d']) ? strtolower(preg_replace('/[^a-z0-9_-]/i', '', $_GET['d'])) : '';
if (!isset($DEST[$d])) { header('Location: /', true, 302); exit; }
$orig = isset($_GET['o']) ? substr(strtolower(preg_replace('/[^a-z0-9_-]/i', '', $_GET['o'])), 0, 24) : '';
if ($orig === '') $orig = 'directo';
$ua = (string)($_SERVER['HTTP_USER_AGENT'] ?? '');
$robot = $ua === '' || preg_match('/bot|crawl|spider|slurp|preview|facebookexternalhit|facebot|whatsapp|telegram|skype|slack|discord|linkedin|twitter|curl|wget|python|headless|monitor/i', $ua)
  || (isset($_SERVER['REQUEST_METHOD']) && $_SERVER['REQUEST_METHOD'] === 'HEAD');
date_default_timezone_set('America/Asuncion');
if (!$robot) {
  $dv = preg_match('/iphone|android.+mobile|mobile/i', $ua) ? 'celular' : (preg_match('/ipad|tablet|android/i', $ua) ? 'tablet' : 'compu');
  @file_put_contents($log, date('Y-m-d H:i:s') . ',' . $d . ',' . $orig . ',' . $dv . "\n", FILE_APPEND | LOCK_EX);
} else {
  // robots y vistas previas (WhatsApp, Facebook, etc.) van aparte: no suman como clics de personas
  $q = 'otro'; foreach (['whatsapp','facebookexternalhit','facebot','telegram','twitter','linkedin','slack','discord','skype','googlebot','bingbot'] as $k) if (stripos($ua, $k) !== false) { $q = $k; break; }
  if ($ua === '') $q = 'sin-agente';
  @file_put_contents($dir . '/robots.csv', date('Y-m-d H:i:s') . ',' . $d . ',' . $orig . ',' . $q . "\n", FILE_APPEND | LOCK_EX);
}
header('Cache-Control: no-store'); header('X-Robots-Tag: noindex');
header('Location: ' . $DEST[$d], true, 302);
