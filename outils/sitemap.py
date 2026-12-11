"""Regénère site/sitemap.xml (accueil + pages dédiées, toutes langues). Usage : python3 outils/sitemap.py site"""
import sys, os, xml.dom.minidom

OUT = sys.argv[1]
D = 'https://appartement-pyrenees-aspin.netlify.app'
here = os.path.dirname(os.path.abspath(__file__))
ns = {'__file__': os.path.join(here, 'pages.py')}
src = open(os.path.join(here, 'pages.py'), encoding='utf-8').read()
exec(src.split('CSS = """')[0].replace('OUT = sys.argv[1]', "OUT=''"), ns)

home = {l: ('' if f == 'index.html' else f) for l, f in ns['HOME'].items()}
groups = [home] + [dict(v) for v in ns['SLUGS'].values()]
out = ['<?xml version="1.0" encoding="UTF-8"?>',
       '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for g in groups:
    for l, p in g.items():
        out.append(f'  <url><loc>{D}/{p}</loc><changefreq>weekly</changefreq>')
        for l2, p2 in g.items():
            out.append(f'    <xhtml:link rel="alternate" hreflang="{l2}" href="{D}/{p2}"/>')
        out.append('  </url>')
out.append('</urlset>')
path = os.path.join(OUT, 'sitemap.xml')
open(path, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
xml.dom.minidom.parse(path)
print(sum(1 for x in out if '<loc>' in x), 'adresses')
