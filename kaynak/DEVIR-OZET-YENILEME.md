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
- Her konu sayfasında **"Neden?" açıklaması** var (kuralın mantığı, 1-2 cümle).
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
- **Geometri: turuncu**, başlık "TYT/AYT Geometri": `yaz_ozet(..., geometri=True)`.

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

## Paralel sohbetler ve kalınan yer
Aynı anda 3 sohbet çalışabilir. Mustafa hangi harfi yazdıysa yalnız o listeyi yap:
- **A:** TYT Matematik, ilk 15 → `kaynak/ozet-durum/A.md`
- **B:** TYT Matematik, kalan 14 → `kaynak/ozet-durum/B.md`
- **C:** TYT Geometri, 13 → `kaynak/ozet-durum/C.md`
Kalınan yer: kendi durum dosyandaki ilk `[x]` olmayan satır. Grubu gönderince `[g]`, yükleyince `[x]` yap ve commit + push et.
AYT (Mustafa sırada TYT'den sonraya koydu; o başlatınca yapılır):
- **D:** AYT Matematik, 22 → `kaynak/ozet-durum/D.md`
- **E:** AYT Geometri, 7 → `kaynak/ozet-durum/E.md`
`yaz_ozet(..., sinav='AYT')` kullanılır.

## Çakışma kuralları (paralel çalışma)
- Yalnız kendi özet klasörlerine ve kendi durum dosyana yaz. `kaynak/ortak/`, `sablon.css`, `geometri.css`, `araclar/` DEĞİŞTİRME;
  ortak dosyada hata bulursan düzeltme, Mustafa'ya söyle.
- Ortak parçalar `kaynak/ortak/ozet_yeni.py` içinde: `neden`, `denemeler`, `sik_hata`, `yaz_ozet` (geometri=True turuncu yapar).
  Örnek kullanım: `kaynak/ozet-pilot-oran/uret.py`. Taşma denetimi: `kaynak/ozet-pilot-oran/tasma.js`.
- Başlamadan ve her yüklemeden önce `git fetch origin +refs/heads/main:refs/remotes/origin/main && git rebase origin/main`.
- `liste.json`, `sitemap.xml`, `k/` başka sohbetle çakışır: bunlarda çakışma çıkarsa elle birleştirme. Rebase'i iptal et,
  yalnız KENDİ henüz gönderilmemiş yayın commit'ini geri al, origin/main'e geç, PDF'leri köke yeniden kopyalayıp `ekle.py` çalıştır, commit + push et.
  `git push --force` yok.

## Biten testler (bilgi)
11 TYT testi 26.12.2026'da yenilendi ve yayımlandı; yeni test işi yok.
