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

---

# Büyük hedef: Türkiye tarihinde kaynak gösterilen bir arşiv olmak
(21 Aralık 2026. Yalnızca fikir, hiçbiri uygulanmadı.)

## A. Önce güven temeli (yeni bölümlerden önce gelmeli)
18. **Yöntem sayfası.** Şunları açıkça yazan bir sayfa:
    - neyin girip neyin girmediği
    - kaynak sıralaması: resmî belge ve mahkeme kararı > ajans > gazete > sosyal medya
    - "iddia" ile "tespit"in nasıl ayrıldığı
    - isim kuralları

    Kaynak gösterilen her arşivin ilk sayfası budur.
19. **Düzeltme politikası ve değişiklik kaydı.** Her kayıtta "ilk yayın / son değişiklik" tarihi olmalı, düzeltmeler açıkça not edilmeli. Hatayı açıkça düzelten site güvenilir sayılır.
20. **Atıf yapılabilirlik.**
    - Her kayda kalıcı bir adres.
    - "Bu kaydı kaynak göster" düğmesi (hazır atıf metni).
    - Kaynak bağlantılarının arşiv kopyası.
    - Yılda bir veri setinin Zenodo gibi bir yerde kalıcı numarayla (DOI) yayınlanması. Akademisyenler ve gazeteciler ancak böyle atıf yapar.
21. **Açık veri.** Tüm bölümler için CSV/JSON indirme ve açık lisans (ör. CC BY). Araştırmacı veriyi alıp kullandıkça site kaynak haline gelir.
22. **Tek ölçü.** Aynı tür olay kimin döneminde, kimin yaptığıyla olursa olsun aynı ölçütle girer. Saldırılarda failin kim olduğuna bakılmaksızın aynı kriter uygulanır. Taraflı görünen bir arşive kaynak olarak güvenilmez. Konsept AKP dönemi olsa da her kayıt kendi kaynağıyla tek başına ayakta durmalı.

## B. Yeni bölümler
23. **Vaatler.** İki katman:
    - **Ölçülebilir hedefler (en sağlam başlangıç).** Orta Vadeli Program, kalkınma planları ve bütçe hedefleri (enflasyon, büyüme, işsizlik, cari açık) ile gerçekleşen TÜİK/TCMB rakamlarının yan yana konması. Yoruma yer bırakmaz.
    - **Seçim vaatleri.** Seçim beyannameleri ve resmî açıklamalardan, tarih ve birincil kaynakla. Durum etiketleri: "yerine getirildi / kısmen / gerçekleşmedi / sürüyor / ölçülemiyor". Her etiketin dayanağı yazılmalı.
24. **Sözler arşivi ("o gün ne denmişti").** Bir olaydan sonra verilen sözler: "bir daha yaşanmayacak", "sorumlular yargılanacak". Sonra ne olduğuyla bağlanır. Mevcut ihmal kayıtlarıyla en doğal bağ budur: aynı tür facianın tekrarlandığı yerde eski söz görünür. Yalnızca birebir, birincil kaynaklı (video ya da resmî metin) alıntılar kullanılmalı.
25. **Krizler.** Ekonomik krizler (kur şokları, enflasyon dönemleri), afetler, salgın gibi dönemler. Her kriz için:
    - zaman çizelgesi
    - o dönemde alınan kararlar
    - resmî verilerle göstergeler
    - o gün yapılan açıklamalar
26. **Saldırılar bölümünü tamamlamak.** Mevcut sekme 25 kayıt. 2002 sonrası tüm büyük saldırılar aynı ölçütle girebilir. Her kayıtta istihbarat uyarısı olup olmadığı ve dava sonucu (mevcut yapıdaki "önlenebilir miydi" ve "ne oldu" alanları) yer almalı.
27. **Yargı takibi ayrı bir görünüm olarak.** Tüm bölümlerdeki davalar tek listede: açıldı / sürüyor / karar / Yargıtay / AYM / AİHM. "Yaklaşan duruşmalar" da burada olur.

## C. Bölümleri birbirine bağlamak
28. **Ortak zaman çizelgesi.** Vaat, kriz, saldırı ve ihmal aynı eksende görünür. "Tarihte bugün" tüm bölümlere genişler.
29. **Çapraz bağlar.** Örnekler: bir deprem kaydı ↔ o deprem sonrası verilen sözler ↔ imar affı vaadi ↔ ilgili davalar. Sitenin asıl değeri bu bağlantılarda olur; tek tek olaylar başka yerde de var.
30. **Kişi ve kurum sayfaları (dikkatli).** Bakanlık, şirket, belediye gibi kurumlar için "bu kurumla ilgili kayıtlar". Kişiler için yalnızca kamu görevlileri ve yalnızca kaynaklı resmî eylemler. İsim kuralları burada da geçerli.

## D. Teknik altyapı
31. **Tek HTML dosyası bu büyüklüğü taşımaz.** Sayfa şimdiden 512 dosya sınırına dayandı. Önerilen yapı:
    - GitHub Pages üzerinde, her bölümün verisi ayrı dosyalarda (JSON/YAML)
    - her kayıt için ayrı sayfa üreten statik bir site (arama motorlarında görünür, atıf yapılabilir)
    - ortak arama

    Buradaki sayfa bir vitrin olarak kalabilir.
32. **Çoklu yansı.** Erişim engeli ihtimaline karşı içeriğin birden fazla yerde (yansı siteler, arşiv kopyaları) tutulması.

## E. İş akışı
33. **İki aşamalı yayın.** Yeni kayıt önce "taslak" olarak girer, ikinci bir kontrolden (insan ya da ayrı bir ajan) geçtikten sonra yayınlanır. Kaynak gösterilen bir site için tek kişinin yazıp yayınlaması risklidir.
34. **Bölüm bölüm ilerlemek.** Önerilen sıra:
    1. güven temeli (A)
    2. ölçülebilir hedefler (23'ün ilk katmanı)
    3. sözler arşivi
    4. krizler
    5. seçim vaatleri

    Her bölüm küçük ama eksiksiz başlamalı.

## F. Riskler
35. **Hukuki risk.** Siyasi içerikli bir arşiv Türkiye'de hakaret davası ve erişim engeli riskiyle karşılaşabilir. Yayın öncesinde bir avukata danışılması iyi olur. Metinler yorumsuz ve kaynaklı kaldıkça risk azalır.
36. **Kapsam büyüdükçe kalite düşer.** Bugünkü standart, yani her kayıtta kaynak, isim kuralları ve tarafsız dil, yeni bölümlerde de aynen korunmalı. Az ama sağlam kayıt, çok ama zayıf kayıttan iyidir.
