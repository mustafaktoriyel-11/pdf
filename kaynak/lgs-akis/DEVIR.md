# Devir notu – Ortaokul · LGS bölümü

Yazıldı: 24 Aralık 2026 gece. Yeni sohbet bu dosyayı main'den okur. Yalnız Mustafa isteyince güncellenir.

## Durum
Yalnız strateji konuşuldu. LGS için hiçbir PDF, sayfa, tema ya da kod değişikliği yapılmadı.
Aynı gün 21 TYT konu özeti yeni konsepte taşındı ve yayında. "Problem" konularına (8 tane) dokunulmadı.

## Mustafa'nın onayladıkları
- Sitede ayrı bir LGS bölümü (ayrı site ya da alan adı değil), lise konseptiyle aynı düzen, farklı renk.
- LGS bölümünün üstünde çipler: LGS · Denemeler · 5. · 6. · 7. · 8. Sınıf. ("Tam olarak böyle")
- LGS ana sayfasında sınava kalan süre; sınıf notları, denemeler, sınav hazırlık yazıları.
- Her konu paketi: özet + test + açıklama yazısı + görseller. Test özetle birlikte çıkar.
- Test 20 soru, 4 şık.

## Önerildi, ayrıca onay sözü yok (uygulamadan önce göster)
- Renk: koyu kırmızı, #A3122E civarı. "Sık hata" kutusu LGS'de sarı-amber zemin.
- Bölüm adı "Ortaokul · LGS". Çipler yalnız LGS bölümünün üstünde. İçeriği olmayan çip görünmez.
- Testin yaklaşık üçte biri senaryolu.
- Sıra: (1) Üslü İfadeler pilot paketi, (2) LGS ana sayfası + 8. sınıf sayfası, (3) 8. sınıfın kalanı gruplar hâlinde, (4) 7, 6, 5. sınıf. Denemeler ayrıca planlanacak.

## Başlama komutu
Mustafa "Üslü İfadeler'e başla" diyince: özet → göster → onay; test → göster → onay; yazı + kapak → göster → onay; yayın.
Onaysız yayın yok. Söylemeden taslak ya da alternatif üretme. Kusurları o sormadan söyle.

## Bilinmesi gerekenler
- LGS merkezî sınavı: 13 Haziran 2027 Pazar (MEB sınav takvimi haberleri). Matematik 20 soru.
- 8. sınıf 2026–2027 konuları (12): Çarpanlar ve Katlar, Üslü İfadeler, Kareköklü İfadeler, Veri Analizi, Olasılık,
  Cebirsel İfadeler ve Özdeşlikler, Doğrusal Denklemler, Eşitsizlikler, Üçgenler, Eşlik ve Benzerlik,
  Dönüşüm Geometrisi, Geometrik Cisimler. Her konuya başlamadan resmî programdan doğrula.
- Maarif modeli kademeli: 8. sınıfın 2027–2028'de yeni programa geçmesi bekleniyor (resmî kaynaktan doğrulanmadı).
  5–7 için güncel tema listeleri henüz çıkarılmadı.
- `araclar/ekle.py` yalnız TYT, AYT ve "N. Sınıf ... Yazılı" PDF'lerini tanıyor; sınıf konu özeti/testi için
  değişiklik gerekir (yazılı numarası yoksa durur). `araclar/sayfalar.py` ve site `js/` tarafında da LGS bölümü gerekir.
  Yayındaki TYT/AYT/yazılı kayıtlarını bozma.
- Blogger teması depoda yok. Yalnız LGS sayfasının içi boyanacaksa stil sayfaya yazılabilir; üst menü ve LGS
  yazıları da boyanacaksa Mustafa'dan tema yedeği istenir (Tema → Özelleştir yanındaki ok → Yedekle, .xml).
  Temayı canlıya Mustafa yükler.

## Şablon ve araçlar
- Ortak şablon: `kaynak/ortak/ayt_ozet.py` (`yaz(..., sinav='TYT')`). LGS için renk ve "8. Sınıf" başlığı
  seçeneği eklenecek; AYT/TYT çıktısı değişmemeli. Örnek: `kaynak/tyt-uslu-ifadeler-konu-ozeti/uret.py`.
- Özet: sayfada 2 kutu, 6–8 kutu/konu, sade dil, büyük şekil. Üslü İfadeler pilotunda TYT'dekiyle aynı örnek olmasın.
- Test ve blog kalıbı, hata listesi, yayın adımları: `kaynak/geo-akis/DEVIR.md`.
  (Oradaki turuncu tema ve 30 soru LGS için geçerli değil.)
- `arac/`: bugünkü yazım brifi, denetim brifi, taşma/çakışma denetimi ve toplu yayın betiği. Yollar
  `/home/claude/is` ve TYT'ye göre yazılı; kullanmadan önce uyarla.

## Model ve kota
- Ana model Sonnet, işler Sonnet ajanlarına; küçük işler Haiku. Her konu yeni sohbette.
- Opus yalnız çözülemeyen çizim, matematik ya da tema sorununda.
- Her özet ve test ikinci bir ajana baştan çözdürülür. Bu adım atlanmaz: TYT denetiminde konuların çoğunda
  testle/eski özetle aynı kurguda örnek çıktı.
- Tahmin: konu paketi başına ~600 bin ajan token'ı; 8. sınıf ~7 milyon (ölçülmedi).
