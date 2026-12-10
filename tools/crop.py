import json
from PIL import Image, ImageEnhance
def grade(i): return ImageEnhance.Color(ImageEnhance.Contrast(i).enhance(1.08)).enhance(1.1)
P='/mnt/project-files/lynchlo-site/content/photos/'
T=json.load(open('/home/user/work/tiles.json'))
for name,(src,asp,w,(fx,fy),z) in T.items():
    im=Image.open(P+src).convert('RGB'); W,H=im.size
    if W/H>asp: ch=H; cw=H*asp
    else: cw=W; ch=W/asp
    cw*=z; ch*=z
    cx=min(max(fx*W-cw/2,0),W-cw); cy=min(max(fy*H-ch*0.3,0),H-ch)
    im=grade(im); c=im.crop((int(cx),int(cy),int(cx+cw),int(cy+ch)))
    w=min(w,int(cw*1.15)); c=c.resize((w,round(w/asp)),Image.LANCZOS)
    c.save(f'/home/user/work/crops/{name}.webp','WEBP',quality=80)
    big=im.copy(); big.thumbnail((1080,1080)); big.save(f'/home/user/work/crops/{name}-full.webp','WEBP',quality=78)
