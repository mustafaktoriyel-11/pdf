"""Konu paketlerini kataloğa ekler. Kullanım (depo kökünde): python3 kaynak/maarif-akis/yukle.py 9-mutlak-deger ...
Yazı kuyruğu: kaynak/maarif-akis/kuyruk.json (gonder.py boşaltır)."""
import json, os, re, shutil, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__)); KOK = os.path.dirname(os.path.dirname(D)); os.chdir(KOK)
sys.path.insert(0, D); sys.dont_write_bytecode = True
from yazi import yol, kisa_ad
ids = sys.argv[1:]
for a in ids:
    for tur, ad in (('konu-ozeti', 'konu-ozeti'), ('test', 'test')):
        shutil.copy(f'kaynak/{a.replace("-", "-sinif-", 1)}-{tur}/cikti.pdf', f'{a.replace("-", "-sinif-", 1)}-{tur}.pdf')
once = [p['id'] for p in json.load(open('liste.json', encoding='utf-8'))['pdfler']]
subprocess.run([sys.executable, 'araclar/ekle.py'], check=True, capture_output=True)
L = json.load(open('liste.json', encoding='utf-8'))
_t = {p['id']: p for p in L['pdfler']}   # eski kayıtların sırası korunur, yeniler sona
L['pdfler'] = [_t[i] for i in once] + [p for p in L['pdfler'] if p['id'] not in set(once)]
P = {p['id']: p for p in L['pdfler']}
kj = os.path.join(D, 'kuyruk.json'); Q = json.load(open(kj, encoding='utf-8')) if os.path.exists(kj) else []
for a in ids:
    m = json.load(open(f'{D}/k/{a}.json', encoding='utf-8')); AD = a.replace('-', '-sinif-', 1)
    for t in ('konu-ozeti', 'test'):
        p = P[f'{AD}-{t}']; p['yazi'] = yol(m); p['ilgili'] = f"{AD}-{'test' if t == 'konu-ozeti' else 'konu-ozeti'}"
        assert p['sinav'] == f"{m['g']}. Sınıf" and p['unite'] == m['ad'], p
    assert P[f'{AD}-test']['soru'] == 20
    bas = f"{m['g']}. Sınıf {m['ad']} – Konu Özeti ve Test"
    if len(bas) > 65: bas = f"{m['g']}. Sınıf {m['ad']}: Özet ve Test"
    yj = os.path.join(D, 'yayinda.json'); Y = json.load(open(yj)) if os.path.exists(yj) else []
    if yol(m) in Y or any(x['yol'] == yol(m) for x in Q): continue
    Q.append(dict(tur='posts', yol=yol(m), adres_basligi=kisa_ad(m), title=bas, labels=[f"{m['g']}. Sınıf"], dosya=f'blogger/yazilar/{AD}.html'))
open('liste.json', 'w', encoding='utf-8').write(json.dumps(L, ensure_ascii=False, indent=1) + '\n')
json.dump(Q, open(kj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, 'araclar/sayfalar.py'], check=True, capture_output=True)
print('katalogda', len(L['pdfler']), '· kuyrukta', len(Q))
