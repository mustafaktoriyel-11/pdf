K = Konu(10, 'iki-kategorik-veri', 'İki Kategorik Değişkenli Veri', ['İki yönlü tablo', 'Toplamlar', 'Göreli sıklık', 'Koşullu sıklık', 'Kümeli sütun grafiği', 'İlişki', 'Neden-sonuç'], 181, 1004,
         testalt=['Tablo okuma', 'Göreli sıklık', 'Koşullu sıklık', 'Grafik', 'İlişki', 'Yorumlama'])
k = K.kutu
def t2(): return tab(['', 'spor yapıyor', 'yapmıyor', 'toplam'], ['kız', '24', '16', '40'], ['erkek', '42', '18', '60'], ['toplam', '66', '34', '100'])
def km(adlar, seriler, w=270, h=110, ym=None, lej=('evet', 'hayır')):
    s = Sek(w, h + 46); m = ym or max(max(x) for x in seriler)
    s.ln((10, h + 4), (w - 8, h + 4), '#222', 1.3); gw = (w - 24) / len(adlar)
    for i, a in enumerate(adlar):
        for j in range(2):
            v = seriler[i][j]; x = 18 + i * gw + j * gw * .36; y = h + 4 - v / m * (h - 16)
            s.dik(x, y, gw * .34, h + 4 - y, '#ffe6c7' if j else DOLGU, TURUNCU if j else MAVI, 1.5)
            s.yz(x + gw * .17, y - 4, str(v), LACIVERT, 11.5)
        s.yz(18 + i * gw + gw * .35, h + 20, a, '#222', 12)
    for j, m_ in enumerate(lej):
        x = 30 + j * 135; s.dik(x, h + 30, 11, 11, '#ffe6c7' if j else DOLGU, TURUNCU if j else MAVI, 1.3); s.yz(x + 16, h + 40, m_, '#222', 11.5, 'start')
    return s.svg()
k('İki Yönlü Tablo', 'İki kategorik özellik aynı kişiler için birlikte sayılır; satır ve sütun toplamları kenarlara yazılır.',
  t2(), 'Her kişi tabloda yalnız bir hücreye girer; bu yüzden toplamlar tutarlı olmalıdır.',
  ('Tabloda spor yapan erkek sayısı kaçtır?', ['erkek satırı, ilk sütun'], '42'),
  ('Spor yapmayanların toplamı kaçtır?', ['16 + 18'], '34'),
  [('Toplam kız sayısı?', '40'), ('Toplam kişi?', '100'), ('“Göz rengi” kategorik mi?', 'Evet')],
  ('Boy (cm) kategorik mi?', 'Sayısal ölçüm nicel değişkendir.', 'Kategorik', 'Nicel'))
k('Göreli Sıklık', 'Hücre / genel toplam: birlikte sıklık. Kenar toplamı / genel toplam: marjinal sıklık.',
  t2() + liste_('kız ve spor yapıyor: 24/100 = %24'),
  'Sayıları orana çevirmek farklı büyüklükte grupları karşılaştırmayı sağlar.',
  ('Erkek ve spor yapmayanların genel içindeki oranı?', ['18/100'], '%18'),
  ('Spor yapanların genel oranı?', ['66/100'], '%66'),
  [('Kızların oranı?', '%40'), ('Kız ve spor yapmayan oranı?', '%16'), ('Dört hücrenin oranları toplamı?', '%100')],
  ('Payda hep satır toplamı mı?', 'Birlikte sıklıkta payda genel toplamdır.', 'satır toplamı', 'genel toplam'))
k('Koşullu Göreli Sıklık', '“… olanlar içinde” dendiğinde payda o grubun toplamıdır.',
  t2() + liste_('kızlar içinde spor yapan: 24/40 = %60', 'erkekler içinde spor yapan: 42/60 = %70'),
  'Grup büyüklükleri farklı olduğundan sayılar değil, grup içi oranlar karşılaştırılır.',
  ('Spor yapanlar içinde kızların oranı?', ['24/66'], '4/11'),
  ('Spor yapmayanlar içinde erkeklerin oranı?', ['18/34'], '9/17'),
  [('Erkekler içinde spor yapmayan?', '%30'), ('Kızlar içinde spor yapmayan?', '%40'), ('Bir satırın koşullu oranları toplamı?', '%100')],
  ('“Kızlar içinde sporcu” = “sporcular içinde kız”', 'Paydalar farklıdır.', '24/40 = 24/66', 'ayrı hesaplanır'))
k('Kümeli Sütun Grafiği', 'Her grup için iki sütun yan yana çizilir.',
  km(['kız', 'erkek'], [(60, 40), (70, 30)], ym=80, lej=('spor yapıyor (%)', 'yapmıyor (%)')),
  'Grup içi yüzdelerle çizilen grafik ilişkiyi doğrudan gösterir.',
  ('Grafikte hangi grubun spor yapma oranı yüksektir?', ['70 > 60'], 'Erkeklerin'),
  ('İki oran arasındaki fark kaç puandır?', ['70 − 60'], '10'),
  [('Kızlarda yapan + yapmayan yüzdesi?', '100'), ('Sütun yüksekliği neyi gösterir?', 'Sıklığı'), ('Gruplar farklı büyüklükteyse hangisi iyi?', 'Yüzde')],
  ('Sayı sütunlarıyla oran yorumlamak', 'Büyük grup her sütunda yüksek görünebilir.', 'sayıya bak', 'grup içi yüzdeye bak'))
k('İlişki Var mı?', 'Koşullu oranlar gruptan gruba belirgin değişiyorsa iki değişken ilişkilidir; hemen hemen aynıysa ilişki görülmez.',
  tab(['', 'kitap okur', 'oran'], ['9. sınıf', '30/50', '%60'], ['10. sınıf', '48/80', '%60']),
  'Oran aynıysa gruba ait olmak okuma durumunu değiştirmiyor demektir.',
  ('Bu tabloda sınıf düzeyi ile okuma arasında ilişki görülür mü?', ['oranlar eşit'], 'Görülmez'),
  ('A grubunda %80, B grubunda %30 ise ne denir?', ['belirgin fark'], 'İlişkili'),
  [('%51 ve %50 için güçlü ilişki denir mi?', 'Hayır'), ('Karşılaştırmada ne kullanılır?', 'Koşullu oran'), ('3 kişilik örneklemden sonuç çıkar mı?', 'Güvenilmez')],
  ('Sayılar farklı → ilişki var', 'Grup büyüklüğü farklı olabilir.', '30 ≠ 48', '%60 = %60'))
k('İlişki, Neden-Sonuç Değildir', 'Birlikte görülen iki durumdan biri ötekinin nedeni olmayabilir; üçüncü bir etken olabilir.',
  formul('dondurma satışı ↑ &nbsp;ve&nbsp; boğulma ↑', 'ortak etken: sıcak hava'),
  'Neden-sonuç için diğer etkenlerin denetlendiği bir deney gerekir.',
  ('“Kahvaltı yapanların notu yüksek” bulgusu kahvaltının notu yükselttiğini kanıtlar mı?', ['uyku, düzen gibi etkenler olabilir'], 'Kanıtlamaz'),
  ('Yalnız tek okulda yapılan anket tüm ülkeye genellenir mi?', ['örneklem sınırlı'], 'Genellenmez'),
  [('Gönüllü katılım yanlılık yaratabilir mi?', 'Evet'), ('İlişki her zaman neden midir?', 'Hayır'), ('Kaynağı belirsiz istatistiğe güvenilir mi?', 'Hayır')],
  ('Haber başlığına bakıp karar vermek', 'Kim, kaç kişi, nasıl seçildi sorulmalı.', 'başlık yeter', 'yöntem incelenir'))

T = K.T
tb = tab(['', 'gözlüklü', 'gözlüksüz', 'toplam'], ['9. sınıf', '18', '42', '60'], ['10. sınıf', '36', '44', '80'], ['toplam', '54', '86', '140'])
tb2 = tab(['', 'otobüs', 'yürüme', 'toplam'], ['A okulu', '90', '60', '150'], ['B okulu', '30', '70', '100'], ['toplam', '120', '130', '250'])
def pct(v): return '%' + ond(v)
S(T, 'Tabloda gözlüklü olan toplam öğrenci sayısı kaçtır?', 54, '18 + 36.', (18, 36, 60, 86), tb)
S(T, 'Aynı tabloya göre 10. sınıflar içinde gözlüklülerin oranı yüzde kaçtır?', 45, '36/80.', (30, 40, 55, 67), yaz=pct)
S(T, 'Aynı tabloya göre 9. sınıflar içinde gözlüklülerin oranı yüzde kaçtır?', 30, '18/60.', (18, 33, 45, 70), yaz=pct)
T.m('Gözlüklüler içinde 9. sınıfların oranı aşağıdakilerden hangisidir?', kesir(1, 3), [kesir(3, 10), kesir(9, 70), kesir(3, 7), kesir(2, 3)], '18/54.', sekil=tb)
S(T, 'Ulaşım tablosuna göre A okulunda otobüsle gelenlerin oranı yüzde kaçtır?', 60, '90/150.', (36, 40, 75, 90), tb2, yaz=pct)
S(T, 'Aynı tabloda B okulunda yürüyenlerin oranı yüzde kaçtır?', 70, '70/100.', (28, 30, 54, 60), yaz=pct)
S(T, 'Ulaşım tablosunda tüm öğrenciler içinde otobüsle gelenlerin oranı yüzde kaçtır?', 48, '120/250.', (36, 52, 60, 75), tb2, yaz=pct)
T.m('Ulaşım tablosuna göre en uygun yorum hangisidir?', 'Okul ile ulaşım biçimi ilişkili görünüyor.', ['İki okulda oranlar aynıdır.', 'A okulunda herkes otobüsle gelir.', 'B okulunda otobüs oranı daha yüksektir.', 'Tablodan oran hesaplanamaz.'], '%60 ve %30 belirgin farklı.', sekil=tb2)
S(T, '200 kişilik bir ankette 80 kişi kadındır ve kadınların %35’i sinemayı seçmiştir. Sinemayı seçen kadın sayısı kaçtır?', 28, '80 · 0,35.', (35, 45, 52, 70))
S(T, '120 öğrencinin 45’i erkek ve kulüp üyesi, 30’u erkek ve üye değildir. Kız öğrenci sayısı kaçtır?', 45, '120 − 75.', (30, 75, 90, 50))
S(T, 'Bir tabloda 1. satır 12 ve 28, 2. satır 33 ve x’tir. İki satırda ilk sütunun koşullu oranı eşit ise x kaçtır?', 77, '12/40 = 33/(33 + x).', (49, 61, 73, 110))
S(T, 'Grafikte her grupta “evet” ve “hayır” sayıları verilmiştir. B grubunda “evet” oranı yüzde kaçtır?', 75, '45/60.', (45, 55, 60, 80), km(['A', 'B'], [(30, 20), (45, 15)]), yaz=pct)
S(T, 'Aynı grafikte toplam katılımcı sayısı kaçtır?', 110, '30 + 20 + 45 + 15.', (75, 95, 100, 120), km(['A', 'B'], [(30, 20), (45, 15)]))
T.m('Aşağıdakilerden hangisi iki <b>kategorik</b> değişkene örnektir?', 'Cinsiyet ve en sevilen ders', ['Boy ve kütle', 'Yaş ve uyku süresi', 'Sıcaklık ve satış', 'Sınav notu ve çalışma saati'], 'İkisi de kategori.')
T.m('“Evinde bitki olanlar daha mutlu” bulgusundan aşağıdakilerden hangisi kesin çıkar?', 'İki durum birlikte görülmüştür.', ['Bitki almak mutlu eder.', 'Mutlu olmak bitki aldırır.', 'Bitkisi olmayan mutsuzdur.', 'Üçüncü bir etken yoktur.'], 'İlişki neden değildir.')
T.m('Bir okulda spor tercihi yalnız spor salonundaki öğrencilere sorulmuştur. Temel sorun nedir?', 'Örneklem yanlıdır.', ['Veri kategoriktir.', 'Tablo iki yönlüdür.', 'Oranlar toplamı 100’dür.', 'Değişken sayısı ikidir.'], 'Tüm okulu temsil etmez.')
T.o(('İki yönlü tabloda', 'Hücrelerin toplamı genel toplama eşittir.', 'Satır içi koşullu oranların toplamı %100’dür.', 'Her hücrenin paydası sütun toplamıdır.'), {1, 2}, 'Payda sorulan koşula bağlıdır.')
S(T, 'Bir ilaç denemesinde ilaç alan 50 kişiden 40’ı, almayan 80 kişiden 48’i iyileşiyor. İki grubun iyileşme oranları farkı kaç puandır?', 20, '80 − 60.', (8, 10, 30, 40))
S(T, 'Tabloda koşullu oranlardan yararlanın: 60 kişilik sınıfın %40’ı erkek; erkeklerin yarısı, kızların üçte biri servis kullanıyor. Servis kullanan kaç kişidir?', 24, '12 + 12.', (20, 25, 30, 36))
T.m('Kümeli sütun grafiğiyle iki grubun sıklıklarını karşılaştırırken grup büyüklükleri çok farklıysa ne yapılmalıdır?', 'Grup içi yüzdeler çizilmelidir.', ['Büyük grup atılmalıdır.', 'Yalnız sayılar çizilmelidir.', 'Eksen ortadan başlatılmalıdır.', 'Gruplar birleştirilmelidir.'], 'Yüzde karşılaştırılabilir yapar.')
T.acik_uclu('150 kişiye “düzenli kahvaltı yapıyor musun?” sorulmuş: 90 kızdan 54’ü, 60 erkekten 30’u evet demiştir.', [('İki yönlü tabloyu oluştur.', 4), ('Kızlar ve erkekler içinde “evet” oranlarını bul.', 3), ('Bulguyu neden-sonuç kurmadan yorumla.', 3)],
  'a) kız 54/36, erkek 30/30, toplam 84/66.<br>b) %60 ve %50.<br>c) Bu örneklemde kızlarda kahvaltı oranı daha yüksek görülmüş; nedeni bu veriden bilinemez.')
T.acik_uclu('Bir haber: “Telefonu gece yanında tutanların %70’i kötü uyuyor, demek ki telefon uykuyu bozuyor.”', [('Haberde eksik olan hangi karşılaştırmadır?', 4), ('Sonucu etkileyebilecek bir üçüncü etken yaz.', 3), ('Daha güvenilir bir araştırma nasıl yapılır?', 3)],
  'a) Telefonu yanında tutmayanların kötü uyuma oranı.<br>b) Örneğin stres ya da ders yükü.<br>c) Rastgele seçilen, yeterli büyüklükte gruplarla, diğer etkenleri denetleyen bir deney.')
K.bitir('İki kategorik özelliği birlikte incelemek için iki yönlü tablo ve kümeli sütun grafiği kullanılır. Koşullu oranları hesaplamayı ve “ilişki var” demenin neden “neden bu” demek olmadığını anlatıyorum.', 'Oran, yüzde, sütun grafiği.', 'koşullu oran = hücre / grup toplamı', 'iki kategorik degiskenli veri')
