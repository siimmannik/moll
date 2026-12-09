# Rakendab v53 kujunduse (pärast v52): python3 patch_v53.py <sisend.html> <väljund.html> <v53.js> <v53.css>
import sys
src,dst,js,css=sys.argv[1:5]
s=open(src,encoding='utf8').read(); J=open(js,encoding='utf8').read(); C=open(css,encoding='utf8').read()
def R(old,new,count=1):
    global s
    n=s.count(old)
    if n!=count: raise SystemExit(f'ANKUR {n}x (oodati {count}): {old[:90]!r}')
    s=s.replace(old,new)
R('family=Bangers&family=Rubik:wght@400;500;700;900&display=swap">','family=Bangers&family=Rubik:wght@400;500;700;900&display=swap">\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Permanent+Marker&family=Patrick+Hand&display=swap">')
i=s.rindex('</style>',0,s.index('<div id="game">')); s=s[:i]+C+'\n'+s[i:]
R("d.dataset.k=H.key;","d.dataset.k=H.key; d.style.setProperty('--hc',H.color);")
R("buildDemo(); heroThumbs();","buildDemo(); heroThumbs(); V53.thumbs();")
R("V52.initUI(); MOLL.V52=V52;","V52.initUI(); MOLL.V52=V52;\n"+J+"\nMOLL.V53=V53;")
open(dst,'w',encoding='utf8').write(s); print('patch v53 OK',len(s))
