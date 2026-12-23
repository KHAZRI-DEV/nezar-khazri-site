"""Optimise les logos et photos fournis (à relancer seulement si les sources changent)."""
import numpy as np, cv2, os
from PIL import Image
B='/tmp/claude-0/-home-user/59287ce5-6387-52bb-8ba0-802708d0eb9f/'; S=B+'images/'; O='/home/user/nezar-site/assets/'
os.makedirs(O+'xp',exist_ok=True)
def key(im):  # white background -> transparency
    a=np.asarray(im.convert('RGB')).astype(float); al=1-a.min(2)/255; al=np.clip(al*1.02,0,1); m=al>0.004
    out=np.zeros(a.shape[:2]+(4,)); 
    for c in range(3): out[...,c]=np.where(m,(a[...,c]-255*(1-al))/np.maximum(al,1e-3),0)
    out[...,3]=al*255; return Image.fromarray(out.clip(0,255).astype('uint8'),'RGBA')
def save(im,p,h):
    im=im.crop(im.getchannel('A').point(lambda a:255 if a>14 else 0).getbbox())
    if im.height>h: im=im.resize((round(im.width*h/im.height),h),Image.LANCZOS)
    im.save(O+p+'.webp',quality=90,method=6); print(p,im.size)
L=dict(zara='87.png',primor='88.png',unitech='89.webp',typology='90.png',salomon='91.png',bluebottle='92.png',maisonsdumonde='93.png',danone='94.webp',nespresso='95.png',royalairmaroc='96.png',decathlon='97.webp',cashplus='99.png',nestle='100.png',pampers='101.webp',linkedin='102.png',facebook='103.webp',instagram='104.webp',powerbi='105.png',excel='106.png',ahrefs='107.png',perplexity='108.webp',gemini='109.webp',amazon='110.webp',openai='111.png',notion='112.png',trello='113.webp',dhl='114.png',chronopost='115.png',dynvibeinsight='116.webp')
for n,f in L.items():
    im=Image.open(S+f)
    im=key(im) if im.mode=='RGB' else im.convert('RGBA')
    if n=='nespresso':  # drop stray red specks
        a=np.array(im); r=(a[...,0].astype(int)-a[...,1]>60)&(a[...,3]>0); a[r]=0; im=Image.fromarray(a)
    save(im,'logos/'+n,130)
P=dict(primor=('119.webp',1000),typology=('122.webp',736),salomon_trail=('120.webp',1600),salomon_urban=('121.webp',1600),blue_bottle=('117.webp',1600),maisons_du_monde=('118.webp',1672),portrait=('123.webp',1080))
for n,(f,w) in P.items():
    im=Image.open(S+f).convert('RGB')
    if im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    n=n.replace('_','-'); im.save(O+f'xp/{n}.webp',quality=86,method=6)
    s=im.copy(); s.thumbnail((640,1138)); s.save(O+f'xp/{n}-s.webp',quality=80,method=6)
    print(n,im.size,os.path.getsize(O+f'xp/{n}.webp'),os.path.getsize(O+f'xp/{n}-s.webp'))
# depth + lens masks packed in one small map: R depth, G lens mask
d=cv2.imread(B+'scratchpad/depth/depth.png',0); H,W=d.shape
d=cv2.dilate(d,np.ones((9,9))); d=cv2.GaussianBlur(d,(0,0),7)
m=np.zeros((H,W),np.uint8)
for p in ([(133,170),(150,148),(200,135),(270,131),(325,138),(345,152),(352,180),(348,225),(332,265),(305,290),(260,303),(210,306),(180,296),(160,265),(145,225),(134,190)],[(420,165),(428,135),(460,112),(520,97),(580,93),(612,98),(625,120),(628,165),(620,215),(600,245),(560,262),(510,267),(475,258),(450,230),(430,195)]):
    cv2.fillPoly(m,[np.array(p,np.int32)+[300,450]],255)
m=cv2.GaussianBlur(cv2.erode(cv2.GaussianBlur(m,(0,0),5)//128*255,np.ones((5,5))),(0,0),2.5)
q=np.dstack([np.zeros_like(d),m,d]); q=cv2.resize(q,(540,960),interpolation=cv2.INTER_AREA)
Image.fromarray(q[...,::-1]).save(O+'xp/portrait-map.webp',quality=92,method=6)
print('map',os.path.getsize(O+'xp/portrait-map.webp'))
im=cv2.imread(S+'123.webp'); o=im.copy(); o[m>128]=(0,0,255); cv2.imwrite(B+'scratchpad/depth/chk.png',cv2.addWeighted(im,.5,o,.5,0)[450:850,300:1040])
