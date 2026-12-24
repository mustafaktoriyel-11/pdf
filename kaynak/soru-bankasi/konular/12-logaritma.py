from cizim import grafik as G
KONU='12.1.2'; SINIF=12; TARIH='2026/12'   # yayın günü
BASLIK='12. Sınıf Logaritma Soruları ve Çözümleri'
ADRES='12 Sinif Logaritma Sorulari'          # Türkçe harfsiz, en çok 39 harf
ETIKET=['12. Sınıf','Logaritma','Soru Bankası']
KART=('Logaritma: 47 soru','5 test, kolaydan zora, çözümlü')
KONU_ADI='logaritma'
YAZILI='Bu konu <a href="https://www.mustafaktoriyel.com/2026/12/12-sinif-matematik-1-donem-2-yazili-konu-ozeti-pdf.html">1. dönem 2. yazılının</a> da kapsamında.'
ANLATIM=('https://www.mustafaktoriyel.com/2026/11/logaritma-konu-ozeti-60-yeni-nesil-soru.html', 'logaritma konu anlatımına')
TESTLER=[('Kolay', '12-0008 12-0011 12-0013 12-0076 12-0077 12-0078 12-0089 12-0155 12-0156'),
 ('Kolay', '12-0158 12-0159 12-0313 12-0428 12-0538 12-0009 12-0010 12-0157 12-0012'),
 ('Orta', '12-0079 12-0080 12-0081 12-0082 12-0083 12-0086 12-0160 12-0088 12-0161 12-0090'),
 ('Orta', '12-0162 12-0163 12-0164 12-0165 12-0166 12-0319 12-0205 12-0431 12-0318'),
 ('Zor', '12-0543 12-0014 12-0084 12-0085 12-0087 12-0167 12-0168 12-0169 12-0325 12-0206')]
CIKAR={}
EK=[]
DUZELT={'12-0163': {'s': '$\\ln\\dfrac{2}{1}+\\ln\\dfrac{3}{2}$ $+\\ln\\dfrac{4}{3}+\\dots+\\ln\\dfrac{n+1}{n}$ $=3$ eşitliğini sağlayan $n$ kaçtır?', 'a': 'Terimlerin çarpımı sadeleşir: $\\ln\\left(\\dfrac21\\cdot\\dfrac32\\cdots\\dfrac{n+1}{n}\\right)$ $=\\ln(n+1)$ $=3$. Buradan $n+1=e^{3}$, $n=e^{3}-1$.'}, '12-0318': {'s': 'Pozitif terimli bir geometrik dizide $\\log a_1+\\log a_2$ $+\\log a_3+\\log a_4+\\log a_5$ $=10$ olduğuna göre $a_3$ kaçtır?', 'a': 'Toplam $\\log(a_1a_2a_3a_4a_5)$ $=\\log a_3^5$ olur. $5\\log a_3=10$, $\\log a_3=2$ ve $a_3=100$.'}, '12-0206': {'a': 'Aritmetik dizide $2\\log_{2}(x+1)$ $=\\log_{2}(x-1)+\\log_{2}(4x-4)$, yani $(x+1)^{2}=4(x-1)^{2}$. Buradan $x+1=2(x-1)$ ya da $x+1=-2(x-1)$: $x=3$ ya da $x=\\dfrac13$. Tanım için $x>1$ olmalı; $x=3$ ($\\log_{2}2,\\ \\log_{2}4,$ $\\ \\log_{2}8$).'}}
SEKIL={}
HATIRLATMA_SEKIL=''
HATIRLATMA=['$\\log_a x=y$ olması $a^y=x$ olmasıyla aynıdır ($a>0$, $a\\neq1$, $x>0$).', '$\\log_a(x\\cdot y)=\\log_a x+\\log_a y$ ve $\\log_a\\dfrac{x}{y}=\\log_a x-\\log_a y$ ($x,y>0$).', '$\\log_a x^n=n\\cdot\\log_a x$, $\\log_a a=1$ ve $\\log_a 1=0$ olur.', 'Taban değiştirme: $\\log_a b=\\dfrac{\\log_c b}{\\log_c a}$.']
