# python3 tools/patch_i18n.py <index.html>   – muudab faili kohapeal
# Paneb tekstitabelid (src/i18n/*.json) ja tõlkefunktsioonid (src/i18n/i18n.js) lehele, kohta <!--__I18N__-->.
import sys,json,glob,os
f=sys.argv[1]; s=open(f,encoding='utf8').read(); root=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','i18n')
tables={os.path.basename(p)[:-5]:json.load(open(p,encoding='utf8')) for p in sorted(glob.glob(os.path.join(root,'*.json')))}
js=open(os.path.join(root,'i18n.js'),encoding='utf8').read()
a='/*__I18N_TABLES__*/{}'
if js.count(a)!=1: raise SystemExit('ANKUR i18n.js')
js=js.replace(a,json.dumps(tables,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
a='<!--__I18N__-->'
if s.count(a)!=1: raise SystemExit('ANKUR i18n')
s=s.replace(a,'<script>\n'+js+'</script>')
open(f,'w',encoding='utf8').write(s); print('patch i18n OK',len(s),'keeli:',','.join(tables))
