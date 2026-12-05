# Pasa los enlaces de anunciantes y APESA del newsletter por /ir.php para medir clics por anunciante.
# Uso: python3 herramientas/newsletter_medir.py site/newsletter-n15-0512.html n15
# Requiere que ir.php del servidor tenga estos destinos (version del 05/12/2026). Si no, los links caen en la portada.
import re,sys
MAP={'https://www.shell.com.py':'shell','https://www.nextar.com.py':'nextar','https://www.aryesparaguay.com.py':'aryes',
'https://arpec-group.com/paraguay':'arpec','https://aesa.com.py':'aesa','https://www.bancard.com.py':'bancard',
'https://www.diesa.com.py/marcas/wayne/':'diesa','https://www.pantallasled.com.py/':'mgpro','https://petroacosaojoao.com.br':'petroaco',
'https://www.instagram.com/steinmaqsa/':'steinmaq','https://www.instagram.com/minibankarg/':'minibank','https://www.deconews.com.ar':'deconews',
'https://topeurbano.com':'topeurbano','https://www.instagram.com/guerra.py/':'guerra','https://www.automotor.com.py':'automotor',
'https://www.indega.com.py':'indega','https://www.lumicorp.com.py':'lumicorp','https://www.instagram.com/rma.py/':'rma',
'https://cabipalmetalmek.com.py/':'cabipal','https://www.nestle.com.py':'nestle','https://www.coca-cola.com/py/es':'cocacola',
'https://www.petropar.gov.py':'petropar','https://www.cervepar.com.py':'cervepar','https://www.cafepar.com.py':'cafepar',
'https://www.instagram.com/dioverti_catering/':'dioverti'}
src,orig=sys.argv[1],sys.argv[2]
h=open(src,encoding='utf-8').read(); n=0
for u,d in MAP.items():
    k=h.count(f'href="{u}"'); h=h.replace(f'href="{u}"',f'href="https://energiaslatam.com/ir.php?d={d}&amp;o={orig}"'); n+=k
h,k=re.subn(r'href="https://energiaslatam\.com/apesa\.html\?[^"]*"',f'href="https://energiaslatam.com/ir.php?d=apesa&amp;o={orig}"',h); n+=k
out=src.replace('.html','-medido.html'); open(out,'w',encoding='utf-8').write(h); print(out,n,'enlaces medidos')
