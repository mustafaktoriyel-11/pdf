from cizim import grafik as G
KONU='9.1.4'; SINIF=9; TARIH='2026/12'
BASLIK='9. Sınıf İşlem Özellikleri Soruları ve Çözümleri'
ADRES='9 Sinif Islem Ozellikleri Sorulari'
ETIKET=['9. Sınıf', 'İşlem Özellikleri', 'Soru Bankası']
KART=('İşlem özellikleri: 40 soru','4 test, kolaydan zora, çözümlü')
KONU_ADI='işlem özellikleri'
YAZILI='Bu konu <a href="https://www.mustafaktoriyel.com/2026/12/9-sinif-matematik-1-donem-2-yazili-konu-ozeti-pdf.html">1. dönem 2. yazılının</a> da kapsamında.'
ANLATIM=None
TESTLER=[('Kolay', '9-0025 9-0104 9-0182 9-0030 9-0185 9-0184 9-0100 9-0183 9-0478 9-0105'),
 ('Orta', '9-0106 9-0362 9-0007 9-0361 9-0186 9-0026 9-0748 9-0028 9-0586 9-0188'),
 ('Orta', '9-0187 9-0097 9-0189 9-0098 9-0373 9-0099 9-0485 9-0027 9-0190 9-0191'),
 ('Zor', '9-0101 9-0029 9-0193 9-0096 9-0192 9-0216 9-0102 9-0380 9-0103 9-0495')]
CIKAR={'9-0603': 'algoritma ve döngü bilgisi istiyor, 2. yazılı kapsamı dışında'}
EK=[]
DUZELT={'9-0185': {'o': ['$10\\,600$', '$10\\,009$', '$10\\,309$', '$9\\,409$', '$10\\,609$']}, '9-0478': {'o': ['$13$\u2060\u2060\u2060\u2060\u2060\u2060', '$13\\sqrt{2}$', '$169$', '$\\sqrt{2}$', '$1$']}, '9-0380': {'o': ['$28$\u2060\u2060\u2060\u2060\u2060\u2060', '$64$', '$16\\sqrt7$', '$2\\sqrt{322}$', '$20\\sqrt7$']}, '9-0495': {'o': ['$11$\u2060\u2060\u2060\u2060\u2060\u2060', '$3\\sqrt{11}$', '$3\\sqrt{5}$', '$9$', '$3\\sqrt{13}$']}, '9-0188': {'a': '$a^2-b^2=(a-b)(a+b)$ özdeşliğinde $a=1{,}01$ ve $b=0{,}99$ alınır. $a-b=0{,}02$ ve $a+b=2$ olduğundan sonuç $0{,}02\\cdot2=0{,}04$ olur.'}, '9-0485': {'a': "Kareler farkında iki çarpan bulunur: $(2x-1)-(x+4)=x-5$ ve $(2x-1)+(x+4)=3x+3$. Buna göre $(x-5)(3x+3)=0$ olur. $x=5$ ya da $x=-1$; toplam $4$'tür."}}
SEKIL={'9-0186':'<svg viewBox="0 0 280 152"><text x="52" y="63" font-size="12" text-anchor="end" fill="#141B3F">x</text><rect x="60" y="24" width="70" height="70" fill="none" stroke="#141B3F" stroke-width="1.2"/><text x="95" y="63" font-size="12" text-anchor="middle" fill="#141B3F">x²</text><text x="95" y="17" font-size="12" text-anchor="middle" fill="#141B3F">x</text><rect x="130" y="24" width="50" height="70" fill="#9AA3C7" fill-opacity=".3" stroke="#141B3F" stroke-width="1.2"/><text x="155" y="63" font-size="12" text-anchor="middle" fill="#141B3F">5x</text><text x="155" y="17" font-size="12" text-anchor="middle" fill="#141B3F">5</text><text x="52" y="123" font-size="12" text-anchor="end" fill="#141B3F">5</text><rect x="60" y="94" width="70" height="50" fill="#9AA3C7" fill-opacity=".3" stroke="#141B3F" stroke-width="1.2"/><text x="95" y="123" font-size="12" text-anchor="middle" fill="#141B3F">5x</text><rect x="130" y="94" width="50" height="50" fill="none" stroke="#141B3F" stroke-width="1.2"/><text x="155" y="123" font-size="12" text-anchor="middle" fill="#141B3F">25</text></svg>',
'9-0191':'<svg viewBox="0 0 280 152"><text x="52" y="68" font-size="12" text-anchor="end" fill="#141B3F">x</text><rect x="60" y="24" width="80" height="80" fill="none" stroke="#141B3F" stroke-width="1.2"/><text x="100" y="68" font-size="12" text-anchor="middle" fill="#141B3F">x²</text><text x="100" y="17" font-size="12" text-anchor="middle" fill="#141B3F">x</text><rect x="140" y="24" width="40" height="80" fill="#9AA3C7" fill-opacity=".3" stroke="#141B3F" stroke-width="1.2"/><text x="160" y="68" font-size="12" text-anchor="middle" fill="#141B3F">3x</text><text x="160" y="17" font-size="12" text-anchor="middle" fill="#141B3F">3</text><text x="52" y="128" font-size="12" text-anchor="end" fill="#141B3F">3</text><rect x="60" y="104" width="80" height="40" fill="#9AA3C7" fill-opacity=".3" stroke="#141B3F" stroke-width="1.2"/><text x="100" y="128" font-size="12" text-anchor="middle" fill="#141B3F">3x</text><rect x="140" y="104" width="40" height="40" fill="none" stroke="#141B3F" stroke-width="1.2"/><text x="160" y="128" font-size="12" text-anchor="middle" fill="#141B3F">9</text></svg>',
'9-0192':'<svg viewBox="0 0 280 132"><text x="52" y="78" font-size="12" text-anchor="end" fill="#141B3F">x−4</text><rect x="60" y="24" width="120" height="100" fill="none" stroke="#141B3F" stroke-width="1.2"/><text x="120" y="78" font-size="12" text-anchor="middle" fill="#141B3F">x(x−4)</text><text x="120" y="17" font-size="12" text-anchor="middle" fill="#141B3F">x</text><rect x="180" y="24" width="80" height="100" fill="#9AA3C7" fill-opacity=".3" stroke="#141B3F" stroke-width="1.2"/><text x="220" y="78" font-size="12" text-anchor="middle" fill="#141B3F">4(x−4)</text><text x="220" y="17" font-size="12" text-anchor="middle" fill="#141B3F">4</text></svg>',
}
HATIRLATMA_SEKIL=''
HATIRLATMA=['Değişme özelliği $a*b=b*a$, birleşme özelliği $(a*b)*c=a*(b*c)$ demektir.', 
 'Birim eleman $e$ için $a*e=e*a=a$ olur. $a$ elemanının tersi $a^{-1}$ ise $a*a^{-1}=a^{-1}*a=e$ olur.', 
 'Çarpmanın toplama üzerine dağılma özelliği: $a(b+c)=ab+ac$.', 
 '$(a+b)^2=a^2+2ab+b^2$, $(a-b)^2=a^2-2ab+b^2$ ve $a^2-b^2=(a-b)(a+b)$.', 
 'Çarpım sıfırsa çarpanlardan en az biri sıfırdır.']
