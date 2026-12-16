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
  "headers": [
    { "source": "/assets/(.*)", "headers": [{ "key": "Cache-Control", "value": "public, max-age=86400" }] }
  ]
}
''')
print('post ok')
