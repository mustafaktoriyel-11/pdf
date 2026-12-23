# Devir notu: 2. yazılı konu özetlerini şekil ağırlıklı biçime geçirme

Yazıldı: 23 Aralık 2026. Yeni sohbette ÖNCE yalnız bu dosyayı oku. Her sohbette TEK sınıf yap.

## Neden
Mustafa: "Konular yazı içinde boğuluyor, matematik böyle bir şey değil." Eski özetler sayfa başına 200–300 kelime. Yeni biçim: şekil + kural + tek cümle.

## Durum
| Sıra | Özet (id) | Klasör (yeni / eski kaynak) | Durum |
|---|---|---|---|
| – | 9-sinif-matematik-1-donem-2-yazili-konu-ozeti | 9-sinif-2-yazili-yeni / 9-sinif-2-yazili | ✅ YAYINDA (5 sayfa, 10 kutu, ~65 kelime/sayfa) |
| 1 | 10-sinif-matematik-1-donem-2-yazili-konu-ozeti | 10-sinif-2-yazili-yeni / 10-sinif-2-yazili | ✅ YAYINDA (5 sayfa, 10 kutu, ~97 kelime/sayfa; Mustafa bu hâliyle onayladı) |
| 2 | 11-sinif-matematik-1-donem-2-yazili-konu-ozeti | 11-sinif-2-yazili-yeni / 11-sinif-2-yazili | ✅ YAYINDA (5 sayfa, 10 kutu, ~100 kelime/sayfa; Mustafa bu hâliyle onayladı) |
| 3 | 12-sinif-matematik-1-donem-2-yazili-konu-ozeti | 12-sinif-2-yazili-yeni / 12-sinif-2-yazili | ✅ YAYINDA (5 sayfa, 10 kutu, ~115 kelime/sayfa; Mustafa bu hâliyle onayladı) |
| 4 | 11-sinif-temel-matematik-1-donem-2-yazili-konu-ozeti | 11-temel-2-yazili-yeni / 11-temel-2-yazili | ✅ YAYINDA (4 sayfa, 8 kutu, ~83 kelime/sayfa; sayfadaki konu listesi (bolumler) eski hâliyle korundu) |

Hedef: 4 Ocak'tan önce hepsi (2. yazılılar 4–15 Ocak haftalarında; 9. sınıf ülke geneli sınav 6 Ocak 2027). Yetişmezse 10. sınıf öncelikli: trafiğin çoğu 9 ve 10. sınıf yazılarından geliyor.
Biten satırı bu tabloda ✅ yap.

## Mustafa'nın kararları (değiştirme)
- Her kutu: üstte büyük şekil + kural + TEK kısa cümle; altta Örnek 1 | Örnek 2 | Sık hata (✗ ve ✓, şekilli). "Neden?" paragrafı ve düz yazı çözüm YOK; çözüm 1–2 satır işlem.
- Sayfada 2 kutu, kutu sayısı ÇİFT, 8–10 kutu. Hedef en çok ~80 kelime/sayfa (2+ harfli kelime).
- Mavi tema, aynı başlık kutusu ve logo. Kutularda "S. 1, 2" test numarası yok. Emoji yok, "sen" dili.
- Renk dili: x mavi, y/f(x) yeşil, cevap turuncu, yanlış kırmızı, ikinci nesne mor + kesikli. Fotokopide de okunsun: dolu/boş nokta, kesikli çizgi, yay sayısı.
- Eski özetteki hiçbir konu düşmez; "Sık yapılan hatalar" ve "Kontrol listesi" kutuları ayrı kutu olmaz, her kutunun "Sık hata" bölümüne dağıtılır.
- PDF'i ona GÖSTER, onay al, sonra yayınla. Onaysız yayın yok. Testlere dokunulmaz.
- "Düzelt/değiştir" derse önce ne istediğini anla. Sorunları o sormadan söyle.

## İş bölümü (kota)
Pilot tek Sonnet ajanıyla ~157 bin token tuttu (yardımcılar sıfırdan yazıldığı için). Şimdi hepsi `grafik.py`de.
1. Ana oturum: eski PDF'i `pdftotext -layout dosya/<sınıf>/<id>.pdf -` ile oku, kutu planını SAYILARIYLA yaz (örnek brif: `brif-9-sinif-ornek.md`). Sayıları ana oturum seçer ve doğrular, ajan sayı uydurmaz.
2. Bir Sonnet ajanı: `uret.py` yazar, en çok 3 basım turu. Aynı anda ikinci ajan yok.
3. Ana oturum: her sayfaya bir kez bakar (100 dpi, ikişer birleştir), matematiği kontrol eder, küçük düzeltmeyi kendisi yapar.

## Araçlar
- `kaynak/yazili-akis/grafik.py`: sayı doğrusu, koordinat düzlemi, üçgen, kutu, sayfa. Kullanımı en üstteki açıklamada. Gerekirse BURAYA yeni yardımcı ekle (birim çember, çubuk grafik, çapraz tablo…), kopyalama.
- `grafik.py`ye 10. sınıfta eklenenler: `oksema` (ok şeması), `karo` (rakam kutucukları), `usler` (asal çarpan tablosu). Çapraz tablo ve sütun grafiği örneği: `kaynak/10-sinif-2-yazili-yeni/uret.py` 10. kutu.
- 12. sınıfta eklenenler: `kutup`, `cizgi`, `egri`, `cember`, `kesik`, `zen`/`zenh` (alt/üst simge), `yayok` (yaylı ok), `cubuklar` (sütunlar).
- Tam örnek: `kaynak/9-sinif-2-yazili-yeni/uret.py`. Baştan sona okuma; `grep -n "^B7=" -A12` gibi bak.
- Basım: `python3 kaynak/bas.py kaynak/<klasör>/konu-ozeti.html /tmp/ozet.pdf`
- Yayın: `python3 kaynak/yazili-akis/yayinla.py ID /tmp/ozet.pdf YYYY-AA-GG "Bölüm 1|Bölüm 2|…"` (PDF, kapak, etiket, liste.json, tanıtım sayfaları; commit yapmaz).

## Bilinen tuzaklar
- 1. SAYFADA yer az (başlık kutusu): büyük şekil en çok ~170 px yüksek olsun, yoksa alttaki örnekler sessizce KESİLİR. Diğer sayfalarda ~250 px. Basımdan sonra her örneğin şekli ve yazısı görünüyor mu bak.
- `KD.yaz` beyaz zeminlidir: etiketi noktadan ÖNCE çiz, yoksa noktanın üstünü örter. Örnek başlığı tek satıra sığsın (~30 karakter). Üstte ~200 px, örnekte ~130 px yükseklik iki kutuya rahat sığıyor.
- Şekil genişliği üstte en çok ~440 px, örneklerde ~226 px.
- `SD`/`KD` ile çizilen her şeyi `assert` ile sayısal kontrol et.
- Pilotta zayıf kalanlar, tekrarlama: 9. kutuda üstteki üçgenler küçük kaldı (boş alan); 5. kutuda "Sık hata" yazısı dar sütuna sıkıştı → "Sık hata" yazısı en çok 4–5 kelime.

## Kutu önerileri (konular eski özetten; sayıları eski PDF'ten al ve doğrula)
**10. sınıf (YAPILDI, son hâli):** 1 Asal çarpanlar ve bölen sayısı · 2 EBOB ve EKOK · 3 Bölünebilme ve kalan · 4 Fonksiyon olma · 5 Bire bir ve örten · 6 Tek ve çift · 7 Grafikten okuma · 8 Üçgende alan · 9 Sinüs, kosinüs ve alan · 10 Çapraz tablo. (Öneriden fark: EBOB–EKOK birleşti, alan ile sinüs–kosinüs ayrıldı; tek kutuya sığmıyordu.)
**11. sınıf (10 kutu):** 1 Çokgende açı ve köşegen · 2 Düzgün çokgen · 3 Dörtgen ailesi (şema) · 4 Paralelkenar, eşkenar dörtgen, dikdörtgen, kare · 5 Yamuk ve deltoit · 6 Dörtgende alan · 7 Serpilme ve korelasyon · 8 Birim çember, derece–radyan · 9 Trigonometrik grafikler ve dönüşüm · 10 Trigonometrik denklem
**12. sınıf (YAPILDI; 1 ve 2 değişti):** 1 Üstel ve logaritma grafiği · 2 Logaritma özellikleri · 3 Üstel/logaritmik denklem ve eşitsizlik · 4 Gerçek hayat modelleri · 5 Dizi ve indirgeme · 6 Aritmetik dizi · 7 Geometrik dizi · 8 Toplam–fark ve iki kat açı · 9 Trigonometrik denklem · 10 Öteleme, simetri, dönme
**11. sınıf Temel (8 kutu):** 1 Doğru orantı · 2 Ters orantı · 3 g(x) = b/x grafiği · 4 Doğru–ters orantı kesişimi ve eşitsizlik · 5 En az / en çok · 6 Dörtgenin temel özellikleri · 7 Özel dörtgenler · 8 Dörtgende açı ve alan

## Yayın adımları
1. `git fetch origin main`; `git merge-base --is-ancestor origin/main HEAD` değilse önce birleştir. Dal `main`'in ucundan açılır.
2. `yayinla.py` → `git status` (yalnız dosya/, k/, kapak/, liste.json, sitemap.xml ve kaynak klasörü değişmeli) → commit → `main`e push (force yok).
3. "pages build and deployment" success olana kadar bekle, sonra kısa rapor ver.
4. Dosya adı ve id AYNI kalır: bağlantılar kırılmaz, Search Console'da yeniden dizin isteği gerekmez, Blogger'a dokunmak gerekmez. Yazıda "N sayfa" gibi bir ifade varsa kontrol et.

## İlgili bilgiler
- MEB, 9. sınıf 6 Ocak sınavının konu dağılımını kılavuzla açıklayacak. Çıkınca 9. sınıf özeti, testi ve blog yazısı (`blogger/yazilar/9-sinif-1-donem-2-yazili.html`) ona göre güncellenir.
- Blog yazılarının güncel hâli `main`de `blogger/yazilar/`; sonlarındaki `<!-- mf-ilgili -->` bölümü ve YKS sayfasındaki `mf-sira` bölümü korunur.
- Bu iş bitince sıra: kalan TYT geometri özetleri (Kenarortay, Üçgende Alan, Açıortay, Özel Üçgenler, Dik Üçgen, Açılar), sonra AYT Türev–İntegral. Onları da Mustafa'ya sorup başla.
