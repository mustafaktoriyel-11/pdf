from cizim import grafik as G
KONU='12.7.1'; SINIF=12; TARIH='2026/12'   # yayın günü
BASLIK='12. Sınıf Çemberin Analitiği Soruları ve Çözümleri'
ADRES='12 Sinif Cemberin Analitigi'          # Türkçe harfsiz, en çok 39 harf
ETIKET=['12. Sınıf', 'Analitik Geometri', 'Soru Bankası']
KART=('Çemberin analitiği: 32 soru','4 test, kolaydan zora, çözümlü')
KONU_ADI='çemberin analitiği'
YAZILI=''
ANLATIM=None                            # (adres, 'x konu anlatımına')
TESTLER=[('Kolay', '12-0755 12-0756 12-0754 12-0757 12-0758 12-0760 12-0759 12-0761'),
 ('Orta', '12-0780 12-0763 12-0764 12-0765 12-0762 12-0766 12-0768 12-0767'),
 ('Orta', '12-0770 12-0771 12-0772 12-0773 12-0782 12-0769 12-0783 12-0774'),
 ('Zor', '12-0775 12-0784 12-0776 12-0785 12-0777 12-0778 12-0779 12-0788')]
CIKAR={}
EK=[]
DUZELT={'12-0784': {'s': '$x^2+y^2-4x$ $+6y+13-4^m$ $+2^{m+1}=0$ çemberinin yarıçapı $\\sqrt{15}$ birim olduğuna göre $m$ kaçtır?'}, '12-0778': {'a': "Merkez $(m,6-2m)$, $r^2=m^2+(6-2m)^2-(7-4m)$ $=5(m-2)^2+9$. En küçük alan $9\\pi$'dir.", 's': '$m$ gerçek sayı olmak üzere $x^2+y^2-2mx$ $+4(m-3)y+7-4m=0$ denklemiyle verilen çemberlerden alanı en küçük olanın alanı kaç birimkaredir?'}, '12-0788': {'s': '$0\\le\\theta<2\\pi$ olmak üzere $x^2+y^2-4x\\sin\\theta$ $+2y+1+6\\cos\\theta=0$ denklemi bazı $\\theta$ değerleri için tek nokta belirtiyor. Elde edilen noktalar arasındaki uzaklık kaç birimdir?', 'a': '$r^2=4\\sin^2\\theta$ $-6\\cos\\theta=0$ ise $\\cos\\theta=\\dfrac12$, $\\theta=\\dfrac\\pi3$ veya $\\dfrac{5\\pi}3$. Noktalar $(\\pm\\sqrt3,-1)$; uzaklık $2\\sqrt3$.'}}
SEKIL={}
HATIRLATMA_SEKIL=''
HATIRLATMA=['Merkezi $(a,b)$, yarıçapı $r$ olan çember $(x-a)^2+(y-b)^2=r^2$ olur.', '$x^2+y^2+Dx+Ey+F=0$ çemberinin merkezi $\\left(-\\dfrac{D}{2},-\\dfrac{E}{2}\\right)$ olur.', 'Merkezin doğruya uzaklığı $d$ ise: $d<r$ iki noktada keser, $d=r$ teğettir, $d>r$ kesmez.', 'Teğet, değme noktasındaki yarıçapa diktir.']

UZUN={'12-0774', '12-0773', '12-0765', '12-0779'}
