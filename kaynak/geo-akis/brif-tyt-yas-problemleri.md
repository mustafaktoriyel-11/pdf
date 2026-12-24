# Brif: TYT Yaş Problemleri
ID: tyt-yas-problemleri-konu-ozeti, tyt-yas-problemleri-yeni-nesil-test
Şablon: kaynak/tyt-sayi-kesir-problemleri-konu-ozeti/uret.py (yeşil tema, aynı CSS, kutu yapısı: kural + Örnek 1 | Örnek 2 + Sık hata).
DEVIR.md'deki geometri tasarım kuralları (turuncu, şekil odaklı) GEÇERSİZ: metin ağırlıklı; şema/tablo yalnız anlamaya yarıyorsa. "Neden?" paragrafı yok, kısa cümle, çözüm kısa işlem, "sen" dili, emoji yok.
Özet: 8 kutu, 4 sayfa (sayfada 2 kutu, sayfalar dolu görünsün):
1. Geçmiş ve Gelecek: t yıl önce x − t, sonra x + t (küçük tablo: dün/bugün/yarın)
2. Yaşlar Toplamı: n kişinin toplamı t yılda n·t değişir (henüz doğmamış kişi tuzağı 6. kutuda)
3. Yaş Farkı: fark değişmez
4. Kat ve Oran: iki farklı zamanda "katı"; oran 3k, 5k
5. "Ben Senin Yaşındayken": iki zamanlı tablo, fark eşitliği
6. Doğum Yılı: yaş = yıl − doğum yılı; henüz doğmamış kişi (toplamda eksi yaş olmaz)
7. Aile ve Ortalama: anne/baba/çocuk soruları, yaş ortalaması
8. Sık Tuzaklar: 4 tipik hata, 2×2
Test: 30 soru + çözüm, kolaydan zora, yaklaşık 1/3 senaryolu (araya serpiştirilmiş), "YENİ NESİL" etiketi yok, özetteki sayı/kurgu tekrar edilmez.
Her cevap assert ile denetlenir; yaşlar tam ve gerçekçi (yaş ≥ 0, anne-çocuk farkı makul). Yıl verilen sorular yıla bağlı kalıp eskimesin (yıl metinde açıkça yazılır).
