# Packs ids listed in packed.txt into foto/pkN.json (20 per pack) and writes const PK into index.html
import json,base64,re
import os; D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')+'/'
ids=[l.strip() for l in open(D+'packed.txt') if l.strip()]
pk={}
for n in range(0,len(ids),20):
  g=ids[n:n+20]; i=n//20
  json.dump({x:base64.b64encode(open(D+'foto/'+x+'.jpg','rb').read()).decode() for x in g},open(D+f'foto/pk{i}.json','w'))
  for x in g: pk[x]=i
s=open(D+'index.html').read()
s=re.sub(r"const PK=\{[^}]*\};","const PK="+json.dumps(pk,separators=(',',':'))+";",s)
open(D+'index.html','w').write(s)
print(len(ids),'packed into',(len(ids)+19)//20,'packs')
