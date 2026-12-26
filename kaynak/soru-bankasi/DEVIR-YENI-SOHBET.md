# Devir: kalan soru bankası yazıları (25.12.2026, 17.10)

**TAMAMLANDI (26.12.2026): 142/142 yayında. Aşağıdaki görev yapıldı, tekrar yapma.**

## Görev
Kalan 46 yazıyı (10 tane 7. sınıf, 20 tane 6. sınıf, 16 tane 5. sınıf) mustafaktoriyel.com'da yayımla
ve sınıf sayfalarına kartlarını ekle. Yayında 96/142. Mustafa bunu onayladı; yayın için ayrıca onay
bekleme. Soruları çözme, sayfaları yeniden hazırlama, alt ajan kullanma.

## Nasıl
1. Depoyu yazma izniyle tam klonla, main'den bir çalışma dalı aç.
2. `cd kaynak/soru-bankasi && python3 sur.py --durum`
3. `python3 sur.py` komutunu ön planda (10 dk sınırı) BİTTİ yazana kadar tekrarla.
4. SINIR (Blogger 429) çıkarsa 62 dk sonrasına kendine zamanlanmış mesaj kur.
   Ayrıntılı kurallar: DEVIR-ORTAOKUL.md.

## Dikkat
- SINIR sonrası açılamayan yazıların dosyaları D dalında (claude/baslik-guncelleme-1223) kalır.
  Onları geri alan bir commit at (yazı HTML'lerini sil; blogger/ekler/yeni.json, ilgili sınıf sayfası ve
  kitaplik/kapaklar.json'ı main'deki haline döndür), D'ye gönder. --force yok.
  Yayında olmayan yazının HTML'i main'e girmesin.
- main'e başka çalışmalar da yazıyor. Her turdan önce main'i al. Hakkımda sayfasına dokunma.
- 7, 6, 5. sınıf bitince birer yazıyı ve sınıf sayfasını tarayıcıda kontrol et
  (5 ve 6'da kütüphane ilk kez çıkacak).
- BİTTİ'de: ORTAOKUL-ADRESLER.md'yi main'e gönder, DEVIR.md durumunu güncelle, kısa rapor ver.
  Adresi 39 harf sınırı için kısaltılan 5 yazı: 6-ortalama-ortanca, 6-ucgen-paralelkenar-alan,
  7-rasyonel-islemler, 7-ucgende-yardimci-elemanlar, 7-yamuk-eskenar-dortgen.

## Bugün yapılan görünüm işleri (bitti, tekrar yapma)
- Kitaplık yeni görünüm ve sesler: kitaplik/kitaplik.css, kitaplik.js, *.mp3
- PDF sitesinde ana sitenin amblemi: css/site.css
- Ana sayfalarda toplam soru sayısı ve yazı kartlarında cilt görseli: gom.js
- AYT deneme kartlarından "En çok" satırı kaldırıldı.

## Tema (depoda değil)
Geçiş ekranına soluk M! amblemi eklenmiş dosya (mf-tema-yeni-3.xml) Mustafa'ya gönderildi;
yükleyip yüklemediği bilinmiyor. Temada yeni değişiklik istenirse önce güncel tema yedeğini iste.
