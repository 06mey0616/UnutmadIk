# Unutmadık — fikir defteri

Bunlar yalnızca not. Hiçbiri uygulanmadı; site sahibinin onayı olmadan uygulanmayacak.
Son güncelleme: 20 Aralık 2026.

## Karar bekleyen kapsam soruları
1. **Sağlık ihmali kategorisi.** Ankara'da 6,5 aylık doğan bir bebek için ambulansta ve hastanede kuvöz olmadığı iddia edildi (Aralık 2026). Sitede sağlık hizmetindeki ihmaller için bir kategori yok. Açılırsa ölçüt şu olabilir: yalnızca resmî soruşturma ya da dava açılmış olaylar; tek tek "tıbbi hata" iddiaları değil, kurumsal eksiklik (kuvöz, ambulans, yoğun bakım yeri yokluğu).
2. **Kundaklama şüpheli yangınlar.** Örnek: Balat yangını, 5 Aralık 2026, Mehmet Yusuf Demir. İtfaiyenin dar sokak ve hatalı park yüzünden zor ulaşması bir ihmal unsuru olabilir. Ama yangın kundaklama şüphesiyle araştırılıyor. Böyle olaylar soruşturma sonucuna kadar bir "izlenen olaylar" notunda bekletilebilir.

## Dava takibi
3. **Yaklaşan duruşmalar listesi.** Sitedeki kayıtlarda bilinen tarihler var: İliç 26 Ocak 2027, Serpil Güral Ocak 2027, Dilovası 23 Mart 2027, Kahramanmaraş okul saldırısı (polisler) 3 Haziran 2027. Bunlar küçük bir "Yaklaşan duruşmalar" kutusunda gösterilebilir. Duruşma günü geçince dava metninin yeniden kontrol edilmesi için bir hatırlatma da olur.
4. **Dava metnine "son kontrol" tarihi.** Her kaydın dava durumunun altına "Son kontrol: Aralık 2026" gibi küçük bir not. Okur bilginin ne kadar güncel olduğunu görür; biz de neyi yeniden taramamız gerektiğini.
5. **Değişiklik günlüğü sayfası.** "Bu ay hangi davalarda karar çıktı, hangi kayıtlar eklendi." Aileler ve gazeteciler için takip kolaylığı.

## Kayıtlar arası bağ
6. **Aynı iş yerinde önceki ölümler.** Örnek: HABAŞ'ta 9 Kasım patlamasından günler önce Eyüp Eğinli öldü. Aynı şirket, fabrika ya da bina için kayıtlar birbirine bağlanabilir ("Bu iş yerinde daha önce: …"). Bunu yalnızca kaynakla doğrulanmış bağlar için yapmak gerek.
7. **Önlem özeti.** Kayıtlardaki "ne yapılabilirdi" maddelerinden en sık geçenler, veriler sayfasında bir liste olabilir. Örnek maddeler: "asansör boşluklarının kapatılması", "uzaklaştırma kararlarının elektronik kelepçeyle desteklenmesi". Hangi önlemin kaç ölümü önleyebileceğini gösterir.

## Kaynak ve doğruluk
8. **Tek kaynaklı kayıtları işaretlemek.** Yalnızca bir kaynağı olan kayıtları dahili bir listede tutup ikinci kaynak aramak. Okura gösterilmez, iş listesi olur.
9. **Kırık bağlantı denetimi.** Haber siteleri bağlantılarını değiştiriyor. Ayda bir tüm kaynak bağlantılarının çalışıp çalışmadığı kontrol edilebilir. Kırık olanlara web.archive.org kopyası eklenebilir.
10. **Kural denetimi betiği.** `tools/check.sh`'ye eklenebilecek kontroller:
    - Dava metninde "tutuklandı" ya da "yargılanıyor" geçip tam ad yazılmış kayıtlar (baş harf kuralı).
    - Kaynağı olmayan kayıtlar.
    - 18 Kasım 2002'den önceki tarihler.

    Bu turda kesinleşmemiş bir mahkûmiyette tam adı ben yazmıştım ve yayından önce elle yakaladım. Bir betik bunu kendiliğinden bulurdu.

## Aileler ve okurlar
11. **Düzeltme / kaldırma talebi yolu.** Ailelerin bir fotoğrafın ya da bilginin düzeltilmesini veya kaldırılmasını isteyebileceği bir iletişim yolu, örneğin bir e-posta adresi. Bir anma sitesi için önemli bir güven işareti. Gelen talepler elle değerlendirilmeli.
12. **Kalıcı kayıt bağlantısı.** Her kayda doğrudan açılan bir adres (örneğin `#habas2026`). Aileler tek bir kaydı paylaşabilir.

## Erişilebilirlik ve teknik
13. **Erişilebilirlik turu.** Tüm fotoğraflarda anlamlı alternatif metin olmalı. Sitenin klavyeyle gezilebildiği ve ekran okuyucuyla okunabildiği kontrol edilmeli.
14. **Dosya sınırı.** Sayfa en fazla 512 dosya tutabiliyor; şu an 508 dosyada. Tekil fotoğrafların hepsi paketlere taşınırsa yer açılır. Bu, yeni fotoğraflar için kalıcı bir çözüm olur.
15. **Araştırmacılar için veri indirme.** veri.json'un CSV hali (ad, tarih, il, kategori, can sayısı, dava durumu, kaynaklar).

## Çalışma düzeni
16. **ChatGPT ve Claude aynı depoda.** İkisi aynı anda çalışırsa değişiklikler çakışabilir. AGENTS.md'ye "işe başlamadan önce son hali çek, bitince hemen gönder" kuralı eklenebilir. Bir araç çalışırken depoda küçük bir "şu an çalışılıyor" notu da tutulabilir.
17. **Fotoğraf kaynağı kuralı.** ChatGPT Wikimedia'dan yer fotoğrafları eklemişti; bunlar kaldırıldı. AGENTS.md'ye açıkça eklenebilir: "Fotoğrafı yalnızca site sahibi gönderir; ajanlar internetten fotoğraf eklemez."
