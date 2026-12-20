# Bir kaydın dava metnini (dv) değiştirir, isteğe bağlı kaynak ekler.
# Kullanım: from setdv import load, setdv, save
#   load(); setdv('kayit_id', 'eski metinden bir parça', 'YENİ TAM METİN', [('Başlık','https://...')]); save()
# Not: setdv dv alanının TAMAMINI yeni metinle değiştirir; ikinci argüman sadece doğru kaydı seçtiğini doğrulamak içindir.
import re, os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'index.html')
s = None
def load():
    global s
    s = open(P, encoding='utf-8').read()
def save():
    open(P, 'w', encoding='utf-8').write(s)
def setdv(i, check, new, src=None):
    global s
    a = s.index("{id:'%s'" % i)
    b = s.index("dv:'", a) + 4
    m = re.compile(r"(?:[^'\\]|\\.)*").match(s, b)
    assert check.replace("'", "\\'") in m.group(0), (i, m.group(0)[:150])
    s = s[:b] + new.replace("'", "\\'") + s[m.end():]
    if src:
        a = s.index("{id:'%s'" % i); b = s.index("k:[", a); depth = 0; j = b + 2; q = False
        while True:
            c = s[j]
            if q:
                if c == '\\': j += 2; continue
                if c == "'": q = False
            else:
                if c == "'": q = True
                elif c == '[': depth += 1
                elif c == ']':
                    depth -= 1
                    if depth == 0: break
            j += 1
        s = s[:j] + ''.join(",['%s','%s']" % (t.replace("'", "\\'"), u) for t, u in src) + s[j:]
    print('ok', i)
