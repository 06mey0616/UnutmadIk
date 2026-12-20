# Unutmadık — proje kuralları

Unutmadık, AKP döneminde Türkiye'de ihmal sonucu hayatını kaybedenler için bir anma arşividir.
Amaç sayıyı artırmak değil, **unutulmamalarını sağlamaktır.**

## Kapsam
- Yalnızca **18 Kasım 2002'den sonraki** ölümler.
- Yalnızca Türkiye. **KKTC dahil değil.**
- İki ana sekme var: **İhmal** ve **Saldırı** (terör saldırıları ayrı sekmede).

## Yazım kuralları
- Metin tarafsız ve kaynaklı olmalı. Kanıtlanmamış iddialarda "iddia", "öne sürdü" gibi ifadeler kullan.
- Kaynakta olmayan hiçbir ayrıntıyı yazma. Emin değilsen yazma.
- Kurbanlar tam adıyla yazılabilir.
- **18 yaş altı failler** baş harfle yazılır (A.B.).
- **Henüz mahkûmiyet olmayan sanıklar** (tutuklu, yargılanan, soruşturulan) baş harfle yazılır.
- Mahkûmiyeti **kesinleşmemiş** sanıklar ad yerine rolüyle yazılır ("sürücü", "müteahhit", "eşi").
- Kesinleşmiş hükümlü yetişkinler, ölmüş failler ve şirketler adıyla yazılabilir.
- Dil Türkçe. Dosyada Kiril harfi olmamalı (`tools/check.sh` kontrol eder).

## Fotoğraf kuralları
- Yalnızca site sahibinin gönderdiği fotoğraflar kullanılır. **Özel kişilerin fotoğrafını internetten kendin indirme.**
- Fotoğraflar **kesinlikle siyah-beyaz** olur, sıcak ton verilmez ("siyah beyaz saygı göstergesidir").
- Tanınabilir sanıkların yüzü gösterilmez.
- Logo, filigran, haber yazısı, siyasi marka/slogan, yaşayan yakınlar ve komşu mezarlar kırpılır. İstisnalar:
  - Naciye Özdemir: fotoğrafın tamamı.
  - Sanko: fotoğraf kırpılmadan.
  - Abdulsellam Baydur: "İş kazası değil cinayet" yazısı tamamen görünmeli.

## Dosya yapısı
- `index.html`: sitenin tamamı. Kayıtlar `const K=[...]` dizisinde.
  - Alanlar: `{id,c,kz,t,a,d,dt,y,o,p,pf,ev,foto,fk,ne,ih,on,dv,de,k}`
  - `t` ad, `a` yaş, `d` tarih, `c` kategori, `dv` dava durumu metni, `k` kaynaklar `[['başlık','url'],...]`
- MESEM kayıtları `const MS=[...]` dizisinde.
- `foto/`: fotoğraflar. Büyük kısmı `foto/pkN.json` paketlerinde (base64, 20'şerli).
  - Yeni foto eklemek için: dosyayı `foto/<id>.jpg` olarak koy, id'yi `packed.txt`'ye ekle, `python3 tools/pack.py` çalıştır.
- `veriler.html`: istatistik sayfası. `veri.json`'u okur.
- `veri.json`: `node tools/gen_veri.js` ile index.html'den üretilir. Elle düzenleme.
- `NOTLAR.md`: bekleyen notlar. Faili meçhul bölümü yapılırsa **Ali Emre Ballı**'yı hatırlat.

## Araçlar
- `tools/setdv.py`: bir kaydın dava metnini ve kaynaklarını günceller.
- `tools/check.sh`: **her değişiklikten sonra çalıştır.** Şunları yapar:
  - Kiril harf kontrolü (0 olmalı)
  - JS sözdizimi kontrolü
  - tarayıcıda açılış testi (`[]` ve üç sayaç)
  - veri.json'u yeniden üretme

## Yayın
- Site GitHub Pages üzerinden yayınlanır (bu repo, `main` dalı).
- Değişiklikten sonra: `sh tools/check.sh`, ardından commit ve push.

## Çalışma tarzı
- Site sahibi sürekli onay istemiyor ("bana sormana gerek yok"). Makul kararları kendin ver, sonunda kısaca bildir.
- Raporları düz, numaralı listeyle ve Türkçe yaz.

## Açık sorular (site sahibinin cevabı bekleniyor)
1. Roboski'nin hangi sekmede duracağı.
2. Burak İlhan kaydının ayrıntıları.
3. Maziye Aslan'ın yaşı.
4. Atilla Öztürk'ün yaşı.
5. A.A. (Altındağ) kaydı.
6. Mum alevinin rengi.
7. Kesinleşmemiş mahkûmiyetlerde baş harf mi kullanılsın (şimdilik rolüyle yazılıyor).
