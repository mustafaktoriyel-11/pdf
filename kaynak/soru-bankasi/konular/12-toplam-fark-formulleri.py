from cizim import grafik as G
KONU='12.3.1'; SINIF=12; TARIH='2026/12'   # yayın günü
BASLIK='12. Sınıf Toplam Fark Formülleri Soruları ve Çözümleri'
ADRES='12 Sinif Toplam Fark Formulleri'          # Türkçe harfsiz, en çok 39 harf
ETIKET=['12. Sınıf','Trigonometri','Soru Bankası']
KART=('Toplam fark formülleri: 62 soru','7 test, kolaydan zora, çözümlü')
KONU_ADI='toplam–fark formülleri'
YAZILI='Bu konu <a href="https://www.mustafaktoriyel.com/2026/12/12-sinif-matematik-1-donem-2-yazili-konu-ozeti-pdf.html">1. dönem 2. yazılının</a> da kapsamında.'
ANLATIM=('https://www.mustafaktoriyel.com/2026/10/trigonometri-konu-ozeti-90-yeni-nesil.html', 'trigonometri konu anlatımına')
TESTLER=[('Kolay', '12-0032 12-0033 12-0034 12-0036 12-0120 12-0121 12-0123 12-0122'),
 ('Kolay', '12-0207 12-0208 12-0209 12-0210 12-0211 12-0212 12-0213 12-0265 12-0356'),
 ('Orta', '12-0357 12-0358 12-0429 12-0035 12-0037 12-0038 12-0118 12-0124 12-0125'),
 ('Orta', '12-0126 12-0214 12-0127 12-0215 12-0128 12-0216 12-0218 12-0217 12-0219'),
 ('Orta', '12-0220 12-0222 12-0221 12-0223 12-0266 12-0224 12-0359 12-0360 12-0361'),
 ('Zor', '12-0362 12-0657 12-0039 12-0040 12-0129 12-0434 12-0130 12-0539 12-0131'),
 ('Zor', '12-0225 12-0228 12-0226 12-0363 12-0227 12-0546 12-0269 12-0659 12-0364')]
CIKAR={}
EK=[]
DUZELT={'12-0036': {'s': '$\\sin 40^\\circ\\cos 20^\\circ$ $+\\cos 40^\\circ\\sin 20^\\circ$ işleminin sonucu kaçtır?', 'a': 'İfade $\\sin(40^\\circ+20^\\circ)$ $=\\sin 60^\\circ$ $=\\dfrac{\\sqrt{3}}{2}$ değerine eşittir.'}, '12-0120': {'a': "Kosinüsün fark formülü $\\cos(a-b)=\\cos a\\cos b$ $+\\sin a\\sin b$'dir. Toplam için işaret $-$, sinüs farkında ise ikinci terimin işareti $-$ olmalıdır; $\\sin(a+b)$ ve $\\sin 2a$ ifadeleri de toplam şeklinde açılmaz."}, '12-0121': {'a': '$\\cos105^\\circ$ $=\\cos(60^\\circ+45^\\circ)$ $=\\cos60^\\circ\\cos45^\\circ$ $-\\sin60^\\circ\\sin45^\\circ$ $=\\dfrac{\\sqrt{2}}{4}$ $-\\dfrac{\\sqrt{6}}{4}$ bulunur.'}, '12-0357': {'a': "Parantez içi $\\sin(70^\\circ-25^\\circ)$ $=\\sin45^\\circ$ $=2^{-\\dfrac12}$ olur. Logaritması $-\\dfrac12$'dir.", 's': '$\\log_2\\left(\\sin70^\\circ\\cos25^\\circ\\right.$ $\\left.-\\cos70^\\circ\\sin25^\\circ\\right)$ ifadesinin değeri kaçtır?'}, '12-0126': {'a': "$x$ ikinci bölgede olduğundan $\\cos x=-\\dfrac{4}{5}$'tir. $\\cos(x+60^\\circ)$ $=\\cos x\\cos60^\\circ$ $-\\sin x\\sin60^\\circ$ $=-\\dfrac{4}{10}$ $-\\dfrac{3\\sqrt{3}}{10}$ $=-\\dfrac{4+3\\sqrt{3}}{10}$ bulunur."}, '12-0266': {'s': 'Bir aritmetik dizinin ilk terimi $a_1=\\cos50^\\circ\\cos5^\\circ$ $+\\sin50^\\circ\\sin5^\\circ$, ortak farkı $d=\\sin50^\\circ\\cos20^\\circ$ $-\\cos50^\\circ\\sin20^\\circ$ olduğuna göre $a_7$ kaçtır?', 'a': '$a_1=\\cos(50^\\circ-5^\\circ)$ $=\\cos45^\\circ$ $=\\dfrac{\\sqrt2}2$, $d=\\sin(50^\\circ-20^\\circ)$ $=\\sin30^\\circ$ $=\\dfrac12$. $a_7=a_1+6d$ $=\\dfrac{\\sqrt2}2+3$.'}, '12-0361': {'s': 'Genel terimi $a_n=\\sin(15n^\\circ)$ $\\cdot\\cos(15n^\\circ)$ olan dizinin ilk $6$ teriminin toplamı kaçtır?', 'a': '$a_n=\\dfrac12\\sin(30n^\\circ)$. Toplam $\\dfrac12\\left(\\dfrac12+\\dfrac{\\sqrt3}{2}\\right.$ $\\left.+1+\\dfrac{\\sqrt3}{2}+\\dfrac12+0\\right)$ $=\\dfrac{2+\\sqrt3}{2}$.'}, '12-0657': {'a': '$\\cos2x=(\\cos x-\\sin x)(\\cos x+\\sin x)$. Sadeleşince limit $\\cos\\dfrac\\pi4$ $+\\sin\\dfrac\\pi4$ $=\\sqrt2$ olur.', 's': '$0<x<\\dfrac{\\pi}{2}$ ve $x\\ne\\dfrac{\\pi}{4}$ için $f(x)$ $=\\dfrac{\\cos2x}{\\cos x-\\sin x}$, $f\\left(\\dfrac{\\pi}{4}\\right)=k$ olarak tanımlanıyor. $f$ sürekli olduğuna göre $k$ kaçtır?'}, '12-0129': {'s': '$\\tan20^\\circ$ $+\\tan25^\\circ$ $+\\tan20^\\circ$ $\\cdot\\tan25^\\circ$ işleminin sonucu kaçtır?', 'a': "$\\tan45^\\circ$ $=\\dfrac{\\tan20^\\circ+\\tan25^\\circ}{1-\\tan20^\\circ\\tan25^\\circ}=1$ olduğundan $\\tan20^\\circ+\\tan25^\\circ$ $=1-\\tan20^\\circ\\tan25^\\circ$ olur. Verilen ifade $1$'e eşittir."}, '12-0225': {'a': 'İki eşitliğin karesini alıp toplayalım: $(\\sin^2a+\\cos^2a)$ $+(\\sin^2b+\\cos^2b)$ $+2(\\sin a\\sin b$ $+\\cos a\\cos b)$ $=\\dfrac14+1$. Buradan $2$ $+2\\cos(a-b)=\\dfrac54$ ve $\\cos(a-b)=-\\dfrac38$.'}}
SEKIL={}
HATIRLATMA_SEKIL=''
HATIRLATMA=['$\\sin(a+b)=\\sin a\\cos b+\\cos a\\sin b$ olur; farkta aradaki işaret eksidir.', '$\\cos(a+b)=\\cos a\\cos b-\\sin a\\sin b$ olur; farkta aradaki işaret artıdır.', '$\\tan(a+b)=\\dfrac{\\tan a+\\tan b}{1-\\tan a\\cdot\\tan b}$ olur.', '$\\sin 2a=2\\sin a\\cos a$ ve $\\cos 2a=\\cos^2 a-\\sin^2 a$ olur.']

UZUN={'12-0216', '12-0122', '12-0360', '12-0659', '12-0213', '12-0227', '12-0219', '12-0040', '12-0358', '12-0123', '12-0223'}
