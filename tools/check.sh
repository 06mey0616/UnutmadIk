#!/bin/sh
# Her değişiklikten sonra çalıştır: sh tools/check.sh
cd "$(dirname "$0")/.."
echo "Kiril harf sayısı (0 olmalı): $(LC_ALL=C.UTF-8 grep -cP "[\x{0400}-\x{04FF}]" index.html)"
python3 - <<'PY'
s=open('index.html',encoding='utf-8').read()
i=s.rfind('<script');j=s.find('>',i)+1;k=s.find('</script>',j)
open('/tmp/unutmadik_check.js','w').write(s[j:k])
PY
node --check /tmp/unutmadik_check.js && echo "JS sözdizimi: OK"
python3 tools/smoke.py 2>/dev/null || echo "smoke.py için: pip install playwright && playwright install chromium"
node tools/gen_veri.js
