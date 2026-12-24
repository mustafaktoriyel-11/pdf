"""PDF kimliklerini ekle.py'nin ünite adından üreteceği adlara çevirir (karekod + yazı bağlantıları), PDF'leri yeniden basar.
Kullanım (depo kökünde): python3 kaynak/lgs-akis/arac/kimlik.py <k> ..."""
import os, re, sys, subprocess
sys.path.insert(0, 'araclar'); from ekle import slug
AD = {'carpanlar': 'Çarpanlar ve Katlar', 'karekoklu': 'Kareköklü İfadeler', 'veri': 'Veri Analizi', 'olasilik': 'Olasılık',
      'cebirsel': 'Cebirsel İfadeler ve Özdeşlikler', 'denklemler': 'Doğrusal Denklemler', 'esitsizlikler': 'Eşitsizlikler',
      'ucgenler': 'Üçgenler', 'eslik': 'Eşlik ve Benzerlik', 'donusum': 'Dönüşüm Geometrisi', 'cisimler': 'Geometrik Cisimler'}
for k in sys.argv[1:]:
    for tur, html in (('konu-ozeti', 'konu-ozeti'), ('yeni-nesil-test', 'test')):
        kl = f'kaynak/lgs-{k}-{tur}'; eski = f'lgs-{k}-{tur}'; yeni = slug(f'LGS-{AD[k]}-{tur}')
        for f in (f'{kl}/uret.py', f'blogger/yazilar/lgs-{k}.html'):
            t = open(f, encoding='utf-8').read(); open(f, 'w', encoding='utf-8').write(t.replace(eski, yeni))
        subprocess.run([sys.executable, '-B', 'uret.py'], cwd=kl, check=True, capture_output=True)
        subprocess.run([sys.executable, 'kaynak/bas.py', f'{kl}/{html}.html', f'{kl}/cikti.pdf'], check=True, capture_output=True)
        h = open(f'{kl}/{html}.html', encoding='utf-8').read(); assert f'/k/{yeni}/' in h, (k, tur, 'karekod')
        ust = re.search(r'name="ust-yazi" content="([^"]*)"', h).group(1)
        assert ust == f'8. Sınıf Matematik • {AD[k]}', (k, ust)
    b = open(f'blogger/yazilar/lgs-{k}.html', encoding='utf-8').read()
    for tur in ('konu-ozeti', 'yeni-nesil-test'):
        assert f'data-pdf="{slug(f"LGS-{AD[k]}-{tur}")}"' in b, (k, tur, 'yazı bağlantısı')
    print(k, 'tamam')
