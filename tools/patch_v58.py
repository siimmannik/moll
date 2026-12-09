# python3 tools/patch_v58.py <index.html (v56-ga)> <v58.js> [lisafailid.js ...]   – muudab faili kohapeal
import sys
f=sys.argv[1]; files=sys.argv[2:]
s=open(f,encoding='utf8').read(); J='\n'.join(open(x,encoding='utf8').read() for x in files)
a="V56.initUI(); MOLL.V56=V56;"
if s.count(a)!=1: raise SystemExit('ANKUR v58')
s=s.replace(a,J+"\nMOLL.V58=V58; MOLL.VM=VM; MOLL.V61=V61; if(typeof V65!=='undefined')MOLL.V65=V65;\n"+a)
open(f,'w',encoding='utf8').write(s); print('patch v58 OK',len(s))
