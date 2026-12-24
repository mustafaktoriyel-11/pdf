# 5. sınıf ilerleme (dal claude/5-sinif-uretim; YAYINLANMADI)
Yedi paket bitti: özet + 20 soruluk test + yazı + kapak. Her birinde ayrı bir ajan 20 soruyu anahtarı görmeden çözdü: 20/20. Denetimde değişen sorulara ana oturum da baktı.
- geometrik-sekiller (Geometrik Şekiller, özet 10 s.): 19. soruda şekil eşkenar göründüğü için cevap gözle tahmin edilebilir.
- dogal-sayilar (Doğal Sayılar, 8 s.): testte soru araları yer yer geniş.
- cevre-ve-alan (Çevre ve Alan, 8 s.): test 1, 2, 4. sayfalarda sütun altı boşluğu.
- kesirler (Kesirler ve Yüzde, 9 s.): test 1–2. sayfalarda soru araları eşit değil.
- veri (İstatistiksel Araştırma, 8 s.): test 3. sayfa sağ sütun altı dörtte bir boş.
- cebirsel-dusunme (Cebirsel Düşünme, 8 s.): 9. soru özetteki gibi terazi kullanıyor (kurgu farklı).
- olasilik (Veriden Olasılığa, 8 s.): test 3–4. sayfalarda az boşluk.

## Yayından önce (kod işi, henüz yapılmadı)
- araclar/ekle.py `5-sinif-` ile başlayan dosyaları tanımıyor ("Yazılı" sanıp durur). Ortaokul kaydı olarak eklenmeli; id DOSYA ADINDAN alınmalı (konu adından türetilirse kesirler, veri, olasilik kimlikleri ve QR/yazı bağlantıları tutmaz).
- Katalogda ortaokul filtresi `LGS`; 5. sınıf için ayrı sınıf/etiket kararı gerek (liselerle karışmamalı; js/katalog.js, gom.js, sayfalar.py).
- blogger/sayfalar/5-sinif-matematik.html: 7 "Yakında" yerine bağlantı.
