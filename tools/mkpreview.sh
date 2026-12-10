#!/bin/bash
# Build /home/user/preview from site/ with relative links for the Claude artifact preview
set -e
META='<meta name="claude:search" content="Preview of a three-page charity website with a dark cinematic hero where the founder portrait assembles from particles, a real-photo mosaic gallery with a lightbox, glass tilt cards, an expanding accordion, a split-screen give or volunteer choice and animated donate and volunteer buttons. Resembles a modern nonprofit landing page.">'
mkdir -p /home/user/preview
cd /home/user/lynchlo-charity-foundation/site
cp -r *.html styles.css site.js images /home/user/preview/
cd /home/user/preview
python3 - "$META" <<'PY'
import re,sys,glob
meta=sys.argv[1]
m={'/':'index.html','/about':'about.html','/get-involved':'get-involved.html','/privacy':'privacy.html'}
for f in glob.glob('*.html'):
    s=open(f).read()
    def rep(x):
        attr,path=x.group(1),x.group(2)
        base,_,frag=path.partition('#')
        out=m.get(base, base[1:])
        if frag: out+='#'+frag
        return f'{attr}="{out}"'
    s=re.sub(r'(href|src)="(/[^"]*)"',rep,s)
    s=re.sub(r"url\((['\"]?)/images/",r"url(\1images/",s)
    s=re.sub(r'<meta name="claude:search"[^>]*>\n?','',s)
    s=s.replace('<head>','<head>\n'+meta,1)
    open(f,'w').write(s)
PY
