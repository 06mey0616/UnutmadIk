# Unutmadık — bekleyen notlar

- **Faili meçhul / şüpheli ölümler bölümü yazılırken hatırlat:** Ali Emre Ballı (46), Finansal Kurumlar Birliği Başkanı, fon soruşturmasında adı geçiyordu; 6 Ekim 2026'da Çekmeköy'de aracında silahla vurulmuş halde ölü bulundu. Kaynaklar: sondakika.com 06.10.2026, paraajansi.com.tr 07.10.2026, Evrensel 06.10.2026.

## Fotoğraf paketleri (Aralık 2026)
Artifact en çok 512 dosya tutuyor. 497 tekil foto + index sabit. Yeni fotolar foto/ içine konur, id'si packed.txt'ye eklenir, F listesine eklenir, sonra `python3 /home/claude/pack.py` çalıştırılır (20'şerli foto/pkN.json üretir, index'teki const PK'yı günceller). Publish: index.html + değişen pkN.json.

## Veriler sayfası
- veriler.html, veri.json dosyasını okur. Kayıt eklenince/değişince: node /home/claude/gen_veri.js (veri.json yeniden üretilir), sonra veri.json da yayınlanır.
- İSİG yıllık serisi veriler.html içinde ISIG dizisinde; toplam index ISIG (38.427) ile eşleşmeli.
