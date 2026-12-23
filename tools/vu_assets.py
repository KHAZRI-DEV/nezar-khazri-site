from PIL import Image
S='/tmp/claude-0/-home-user/59287ce5-6387-52bb-8ba0-802708d0eb9f/images/'; O='/home/user/nezar-site/assets/'
def save(im,p,h):
    im=im.crop(im.getchannel('A').point(lambda a:255 if a>12 else 0).getbbox())
    if im.height>h: im=im.resize((round(im.width*h/im.height),h),Image.LANCZOS)
    im.save(O+p+'.webp',quality=92,method=6); print(p,im.size)
def icon(im):  # first connected block of columns = the symbol on the left of the wordmark
    a=im.getchannel('A').point(lambda a:255 if a>12 else 0); im=im.crop(a.getbbox()); a=im.getchannel('A')
    cols=[a.crop((x,0,x+1,im.height)).getextrema()[1]>12 for x in range(im.width)]
    return im,cols
for n,f in dict(claude='80.webp',klaviyo='81.png',slack='82.png',trustpilot='83.png',reddit='84.webp',weatherapi='85.png').items():
    im=Image.open(S+f).convert('RGBA'); save(im,'logos/'+n,110)
    if n=='klaviyo': continue
    c,cols=icon(im); gap=max(4,c.width//60); x=c.height//2; run=0
    while run<gap and x<c.width: run=run+1 if not cols[x] else 0; x+=1
    save(c.crop((0,0,x,c.height)),'tools/'+n,160)
