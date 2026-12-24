from cizim import grafik as G
KONU='9.1.2'; SINIF=9; TARIH='2026/12'
BASLIK='9. Sınıf Gerçek Sayı Aralıkları Soruları ve Çözümleri'
ADRES='9 Sinif Sayi Araliklari Sorulari'
ETIKET=['9. Sınıf', 'Aralıklar', 'Soru Bankası']
KART=('Gerçek sayı aralıkları: 40 soru','4 test, kolaydan zora, çözümlü')
KONU_ADI='gerçek sayı aralıkları'
YAZILI='Bu konu <a href="https://www.mustafaktoriyel.com/2026/12/9-sinif-matematik-1-donem-2-yazili-konu-ozeti-pdf.html">1. dönem 2. yazılının</a> da kapsamında.'
ANLATIM=None
TESTLER=[('Kolay', '9-0076 9-0004 9-0162 9-0016 9-0163 9-0005 9-0079 9-0164 9-0084 9-0006'),
 ('Orta', '9-0477 9-0080 9-0077 9-0017 9-0209 9-0746 9-0078 9-0081 9-0359 9-0083'),
 ('Orta', '9-0073 9-0165 9-0211 9-0018 9-0169 9-0074 9-0166 9-0369 9-0167 9-0585'),
 ('Zor', '9-0075 9-0168 9-0170 9-0483 9-0082 9-0171 9-0370 9-0172 9-0379 9-0494')]
CIKAR={}
EK=[]
DUZELT={'9-0074': {'s': "$(2k-1,\\,k+6]$ aralığı boş küme olmadığına göre $k$'nın alabileceği bütün değerlerin kümesi aşağıdakilerden hangisidir?", 'a': "Aralığın boş olmaması için sol uç sağ uçtan küçük olmalıdır: $2k-1<k+6$ ise $k<7$. $k$'nın alabileceği değerlerin kümesi $(-\\infty,7)$ olur."}, '9-0585': {'s': "Şekildeki ikizkenar üçgende $|AB|=|AC|$'dir. $|BC|<|AB|$ olduğuna göre derece ölçüsü $x$ olan $A$ açısı için $x$'in alabileceği bütün değerlerin kümesi aşağıdakilerden hangisidir?"}}
SEKIL={'9-0746':'<svg viewBox="0 0 300 60"><line x1="8" y1="36" x2="292" y2="36" stroke="#141B3F" stroke-width="1.5"/><line x1="30" y1="32" x2="30" y2="40" stroke="#141B3F" stroke-width="1"/><text x="30" y="53" font-size="11" text-anchor="middle" fill="#141B3F">−6</text><line x1="50" y1="32" x2="50" y2="40" stroke="#141B3F" stroke-width="1"/><text x="50" y="53" font-size="11" text-anchor="middle" fill="#141B3F">−5</text><line x1="70" y1="32" x2="70" y2="40" stroke="#141B3F" stroke-width="1"/><text x="70" y="53" font-size="11" text-anchor="middle" fill="#141B3F">−4</text><line x1="90" y1="32" x2="90" y2="40" stroke="#141B3F" stroke-width="1"/><text x="90" y="53" font-size="11" text-anchor="middle" fill="#141B3F">−3</text><line x1="110" y1="32" x2="110" y2="40" stroke="#141B3F" stroke-width="1"/><text x="110" y="53" font-size="11" text-anchor="middle" fill="#141B3F">−2</text><line x1="130" y1="32" x2="130" y2="40" stroke="#141B3F" stroke-width="1"/><text x="130" y="53" font-size="11" text-anchor="middle" fill="#141B3F">−1</text><line x1="150" y1="32" x2="150" y2="40" stroke="#141B3F" stroke-width="1"/><text x="150" y="53" font-size="11" text-anchor="middle" fill="#141B3F">0</text><line x1="170" y1="32" x2="170" y2="40" stroke="#141B3F" stroke-width="1"/><text x="170" y="53" font-size="11" text-anchor="middle" fill="#141B3F">1</text><line x1="190" y1="32" x2="190" y2="40" stroke="#141B3F" stroke-width="1"/><text x="190" y="53" font-size="11" text-anchor="middle" fill="#141B3F">2</text><line x1="210" y1="32" x2="210" y2="40" stroke="#141B3F" stroke-width="1"/><text x="210" y="53" font-size="11" text-anchor="middle" fill="#141B3F">3</text><line x1="230" y1="32" x2="230" y2="40" stroke="#141B3F" stroke-width="1"/><text x="230" y="53" font-size="11" text-anchor="middle" fill="#141B3F">4</text><line x1="250" y1="32" x2="250" y2="40" stroke="#141B3F" stroke-width="1"/><text x="250" y="53" font-size="11" text-anchor="middle" fill="#141B3F">5</text><line x1="270" y1="32" x2="270" y2="40" stroke="#141B3F" stroke-width="1"/><text x="270" y="53" font-size="11" text-anchor="middle" fill="#141B3F">6</text><line x1="110" y1="36" x2="250" y2="36" stroke="#1E3BD6" stroke-width="3.2"/><circle cx="110" cy="36" r="4" fill="#1E3BD6" stroke="#1E3BD6" stroke-width="1.8"/><circle cx="250" cy="36" r="4" fill="#1E3BD6" stroke="#1E3BD6" stroke-width="1.8"/><text x="10" y="23" font-size="12" text-anchor="middle" fill="#141B3F" font-weight="bold">A</text></svg>'}
HATIRLATMA_SEKIL=''
HATIRLATMA=['$[a,b]$ aralığında uçlar dahildir, $(a,b)$ aralığında dahil değildir. Sayı doğrusunda dahil olan uç dolu, olmayan uç boş noktayla gösterilir.', 
 'Aralığın $\\infty$ ve $-\\infty$ tarafı her zaman açık yazılır.', 
 '$A\\cap B$ ortak elemanlardır, $A\\cup B$ iki kümenin bütün elemanlarıdır, $A\\setminus B$ ise $A$’da olup $B$’de olmayan elemanlardır.', 
 '$r>0$ için $|x-a|\\le r$ eşitsizliğinin çözüm kümesi $[a-r,\\,a+r]$ aralığıdır.']
