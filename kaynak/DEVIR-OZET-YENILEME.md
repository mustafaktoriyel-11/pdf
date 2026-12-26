# Devir: YKS konu özetlerini yeniden yazma (26.12.2026)

Bu dosyayı oku ve uygula. Sohbet Türkçe, kısa yazılır (Mustafa telefondan okuyor).

## İş
TYT ve AYT konu özetlerinin hepsi (71 adet, şu an 302 sayfa) ortaokul konu özeti düzeninde EN BAŞTAN yazılacak.
- Örnek düzen: `dosya/7/7-sinif-oran-oranti-konu-ozeti.pdf` (kaynağı `kaynak/7-sinif-oran-oranti-konu-ozeti/uret.py`).
- YKS için onaylı pilot: `kaynak/ozet-pilot-oran/` (uret.py + cikti.pdf). Birebir bu yapıda devam et.

## Mustafa'nın kararları
- Sıra: **önce TYT Matematik (29)**, sonra TYT Geometri (13), AYT Matematik (22), AYT Geometri (7).
- Onay: **5'li gruplar**. 5 özeti gönder, onay gelince yükle. Onaysız yükleme yok.
- **Sayfa başına bir konu.** Özetlerin uzaması kabul (yaklaşık iki kat).
- Her konu sayfasına **"Neden?" açıklaması** eklenecek (pilotta yok; kuralın mantığını 1-2 cümleyle anlat).
- Sona karışık tekrar sayfası istenmedi.

## Sayfa yapısı
1. Kural / tanım (kısa, sade Türkçe, "sen" dili)
2. Şekil (yalnız konuya doğal uyuyorsa; zorlama şekil olmaz)
3. Formül kutuları
4. **Neden?** 1-2 cümle
5. Örnek 1, Örnek 2 (çözümlü, kolaydan zora)
6. Sen dene 1-3: cevap sağda ters yazılı, altında noktalı "İşlem alanın"; sonuncusu TYT/AYT düzeyinde
7. Sık hata: yanlış / doğru ve bir satır nedeni

Eski özetteki hiçbir konu, kural ve formül düşmez (`pdftotext -layout` + sayfa görüntüsüyle bak).
"Yeni nesil" yazısı ve gereksiz kutu olmaz. Problem konularının özetleri de listede (dokunma yasağı yalnız Problemler TESTLERİ içindi).

## Renk
- Matematik: TYT mavisi (`ortak/ayt_ozet.py` varsayılanı).
- **Geometri: turuncu** (`geometri.css` + `<meta name="tema" content="turuncu">`, başlık "TYT/AYT Geometri"; şekil çizgileri de turuncu).
  `ayt_ozet.yaz` içinde turuncu tema henüz yok; `ortak/tyt_yardim.py` içindeki `Geometri.html()` örneğine bak.

## Üretim ve kontrol
- `kaynak/<id>/uret.py` yeniden yazılır → `konu-ozeti.html` → `python3 ../bas.py konu-ozeti.html cikti.pdf`.
- Her cevabı Python ile bağımsız hesapla/assert et. Göndermeden önce tüm sorular ve cevapları bir kez daha oku
  (test işinde `next(n for n in range(1,..) if comb(n,2)==comb(n,3))` n=1 bulup yanlış anahtar üretmişti).
- Her sayfaya görüntüsünden bak: alttaki "Sık hata" kutusu taşıp kesilebiliyor; yazı çizgiye/yazıya binmemeli.
- `kaynak/ozet-talimat.md` eski yenilemeden kalma; dal/yol bilgileri ve düzeni geçersiz, yalnız şekil çakışma kuralları geçerli.

## Yükleme (onaydan sonra)
1. `cp kaynak/<id>/cikti.pdf <depo kökü>/<id>.pdf`  (id aynı kalır)
2. `python3 araclar/ekle.py`  (dosya/, kapak/, liste.json, k/, sitemap güncellenir; Blogger yazıları PDF'i siteden gösterir)
3. commit + `git push origin HEAD:main`; Pages yayınını `gh run list -R mustafaktoriyel-11/pdf` ile kontrol et.
Not: Geometri özetlerinde `ekle.py` başlığı "<Konu> – Konu Özeti" yapar; yükledikten sonra liste.json'da kontrol et.

## İlk grup (TYT Matematik)
Temel Kavramlar 1, Temel Kavramlar 2, Sayı Basamakları, Bölme ve Bölünebilme, EBOB – EKOK.
Kalan sıra `araclar/ekle.py` içindeki `SIRA['TYT']` listesidir.

## Biten testler (bilgi)
11 TYT testi 26.12.2026'da yenilendi ve yayımlandı; yeni test işi yok.
