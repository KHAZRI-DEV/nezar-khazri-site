import re,glob
OUT='/home/user/nezar-site'
D=r'https://nezar-khazri\.vercel\.app'
for f in glob.glob(f'{OUT}/**/*.html',recursive=True)+[f'{OUT}/sitemap.xml']:
    s=open(f).read()
    s=re.sub(rf'({D}(?:/en)?/cas/[a-z0-9-]+)(?=["<])', r'\1.html', s)
    s=re.sub(rf'({D}/en)(?=["<])', r'\1/', s)
    open(f,'w').write(s)
open(f'{OUT}/vercel.json','w').write('''{
  "trailingSlash": true,
  "redirects": [
    { "source": "/cv/nezar-khazri-cv.pdf", "destination": "/cv/Nezar-Khazri-CV-FR.pdf", "permanent": false },
    { "source": "/cv/nezar-khazri-cv-en.pdf", "destination": "/cv/Nezar-Khazri-CV-EN.pdf", "permanent": false }
  ],
  "headers": [
    { "source": "/assets/(.*)", "headers": [{ "key": "Cache-Control", "value": "public, max-age=86400" }] }
  ]
}
''')
# old automation study now lives inside the Vuarnet study: keep the old links working
for pre,lang,txt in (('','fr','Cette étude fait maintenant partie du projet Vuarnet.'),('en/','en','This study is now part of the Vuarnet project.')):
    u='vuarnet-reduction-retours-produit.html#ecosysteme'
    open(f'{OUT}/{pre}cas/automatisation-parcours-client-n8n.html','w').write(f'<!doctype html><html lang="{lang}"><meta charset="utf-8"><title>Vuarnet · Nezar Khazri</title><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url={u}"><link rel="canonical" href="https://nezar-khazri.vercel.app/{pre}cas/vuarnet-reduction-retours-produit.html"><p>{txt} <a href="{u}">Vuarnet →</a></p></html>')
print('post ok')
