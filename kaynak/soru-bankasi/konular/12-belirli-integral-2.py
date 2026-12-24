from cizim import grafik as G
KONU='12.6.2'; SINIF=12; TARIH='2026/12'   # yayın günü
BASLIK='12. Sınıf Belirli İntegral 2 Soruları ve Çözümleri'
ADRES='12 Sinif Belirli Integral Sorulari 2'          # Türkçe harfsiz, en çok 39 harf
ETIKET=['12. Sınıf', 'İntegral', 'Soru Bankası']
KART=('Belirli integral 2: 55 soru','6 test, kolaydan zora, çözümlü')
KONU_ADI='belirli integral'
YAZILI=''
ANLATIM=('https://www.mustafaktoriyel.com/2026/11/integral-konu-ozeti-90-yeni-nesil-soru.html', 'integral konu anlatımına')
TESTLER=[('Kolay', '12-0662 12-0635 12-0664 12-0637 12-0668 12-0666 12-0690 12-0692 12-0694'),
 ('Kolay', '12-0698 12-0719 12-0721 12-0723 12-0696 12-0639 12-0725 12-0641 12-0750'),
 ('Orta', '12-0643 12-0674 12-0670 12-0678 12-0672 12-0680 12-0676 12-0699 12-0682'),
 ('Orta', '12-0705 12-0701 12-0707 12-0703 12-0709 12-0728 12-0711 12-0730 12-0726'),
 ('Orta', '12-0732 12-0734 12-0747 12-0736 12-0751 12-0738 12-0786 12-0645 12-0647'),
 ('Zor', '12-0685 12-0687 12-0689 12-0714 12-0716 12-0740 12-0744 12-0742 12-0749 12-0789')]
CIKAR={}
EK=[]
DUZELT={'12-0750': {'s': 'Sürekli bir $f$ fonksiyonu için $\\int_{1}^{4}f(x)\\,dx$ $+\\int_{4}^{8}f(x)\\,dx$ $-\\int_{6}^{8}f(x)\\,dx$ ifadesi her zaman aşağıdakilerden hangisine eşittir?'}, '12-0709': {'s': '$\\int_{0}^{2}(x^3+1)\\,dx$ $+\\int_{2}^{0}(x^3-6x)\\,dx$ toplamının değeri kaçtır?', 'a': 'Toplam $\\int_{0}^{2}\\big((x^3+1)-(x^3-6x)\\big)\\,dx$ $=\\int_{0}^{2}(6x+1)\\,dx=14$.'}, '12-0714': {'s': '$\\int_{0}^{3}\\lvert x^2$ $-4\\rvert\\,dx$ integralinin değeri kaçtır?', 'a': "İfade $x=2$'de işaret değiştirir. $\\int_{0}^{2}(4-x^2)\\,dx$ $+\\int_{2}^{3}(x^2-4)\\,dx$ $=\\dfrac{16}{3}+\\dfrac73$ $=\\dfrac{23}{3}$."}}
SEKIL={}
HATIRLATMA_SEKIL=''
HATIRLATMA=["$F'=f$ ve $f$ sürekli ise $\\int_a^b f(x)\\,dx=F(b)-F(a)$ olur.", 'Sınırlar yer değiştirirse integralin işareti değişir.', '$x$ ekseninin altında kalan bölge integrale eksi değerle katılır.', 'İki eğri arasındaki alan, üstteki ile alttakinin farkının integralidir.']
