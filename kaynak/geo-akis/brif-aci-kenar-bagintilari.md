# Brif: TYT Geometri – Açı–Kenar Bağıntıları

- KONU (üst yazı ve başlıkta aynen, uzun çizgi, boşluksuz): Açı–Kenar Bağıntıları
- OZET-ID: tyt-aci-kenar-bagintilari-konu-ozeti
- TEST-ID: tyt-aci-kenar-bagintilari-yeni-nesil-test
- Görsel ve yazı adı: tyt-aci-kenar-bagintilari
- YKS etiketi (düğmenin aradığı, kısa çizgi): `Açı-Kenar Bağıntıları`; diğer etiketler: Geometri, TYT
- Yazı başlığı: "Açı–Kenar Bağıntıları Konu Özeti & 30 Yeni Nesil Soru". Başlıkta ı var, json'a şunu da koy: "adres_basligi": "Açi–Kenar Bağintilari Konu Özeti & 30 Yeni Nesil Soru"
- Başlık altı: Büyük açı–büyük kenar • Üçgen eşitsizliği • Tam sayı değerleri • Dar ve geniş açı • Ortak kenarlı üçgenler • En uzun, en kısa kenar • İçteki nokta • Sık tuzaklar

## Kutular (öneri; sayıları yazar ajan python ile doğrular)
1. Büyük açı – büyük kenar: A > B > C ise a > b > c. Renk ve yay kuralı burada da geçerli: kenar, karşısındaki açının renginde.
2. Üçgen eşitsizliği: |b − c| < a < b + c. Şekil: pergelle açılıp kapanan iki çubuk, iki uçta düz çizgiye dönüşüyor.
3. Tam sayı değerleri: 5 ve 8 verilince 3 < x < 13; en küçük 4, en büyük 12, 9 değer. Şekil: sayı doğrusu, uçlar açık daire.
4. Dar ve geniş açı: a² < b² + c² ise A dar, a² > b² + c² ise A geniş, eşitse dik. Şekil: üç üçgen yan yana.
5. Ortak kenarlı iki üçgen: ortak kenar iki eşitsizliği de sağlar, kesişim alınır.
6. En uzun / en kısa kenar: iki üçgenli şekilde ortak kenar üzerinden zincir kur.
7. İçteki nokta: P üçgenin içindeyse çevre/2 < |PA| + |PB| + |PC| < çevre; |PB| + |PC| < |AB| + |AC|.
8. Sık Tuzaklar (2×2): eşitlik dâhil sanma; 2, 3, 5 üçgen olmaz; yalnız şekle bakıp uzun sanma; "tam sayı" denmediyse değer sayılmaz.

## Dışarıda bırak
Kosinüs ve sinüs teoremi, trigonometri. Pisagor'u yeniden anlatma (Dik Üçgen ve Pisagor özetinde). Eşkenar ve ikizkenar özellikleri Özel Üçgenler'de.

## Test sahneleri için fikir (şekli gerçekten çizilir)
GPS'te üç şehir arası mesafe aralığı, iki kollu vinç, pergel, makaslı lift, çadır direği, köprü kirişi, köpeğin iki tasma ipi, robot kol, kapı ve çekme teli, futbolda pas uzunluğu, kamp alanında üç çadır, açılır güneşlik, telefon baz istasyonu, uçurtma ipi, gemi–fener mesafesi.
DİKKAT: Benzerlik testindeki sahneleri (lamba, ayna, çift merdiven, nehir, flama, makas, dağ evi, rampa, drone, bilardo, vitray vb.) tekrar etme.
Eşitsizlik sorularında şekil tek bir değeri gösterir; sonucu ele vermemesi için "en çok / en az / kaç farklı tam sayı" sorularında bilinmeyen uzunluğu ortalama bir değerde çiz.
