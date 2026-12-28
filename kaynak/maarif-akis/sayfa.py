"""Sınıf sayfasının “… matematik konuları” bölümünü Maarif konu yazılarına bağlar (yalnız o bölüm değişir).
Kullanım: python3 sayfa.py 9   → blogger/sayfalar/9-sinif.html yazılır, yayın için yeni.json hazırlanır."""
import hashlib, json, os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); KOK = os.path.dirname(os.path.dirname(D)); os.chdir(KOK)
sys.path.insert(0, D); sys.dont_write_bytecode = True
from yazi import yol
B = 'https://www.mustafaktoriyel.com'
T = json.load(open(f'{D}/temalar.json', encoding='utf-8'))
g = sys.argv[1]; p = f'blogger/sayfalar/{g}-sinif.html'; s = open(p, encoding='utf-8').read()
eski_sha = hashlib.sha256(s.strip().encode()).hexdigest()
def m(k): return json.load(open(f'{D}/k/{g}-{k}.json', encoding='utf-8'))
ic = (f'<h2>{g}. sınıf matematik konuları</h2>\n<p>Konular 2026 Maarif Modeli programındaki sırayla. Her konunun altında özet PDF’i ile 20 çoktan seçmeli ve 2 açık uçlu sorudan oluşan test var.</p>\n')
for i, (ad, aciklama, ks) in enumerate(T[g], 1):
    ic += f'<div class="mf-s9-t"><h3>{i}. {ad}</h3><p>{aciklama}</p><ul>' + ''.join(f'<li><a href="{B}{yol(m(k))}">{m(k)["ad"]}</a></li>' for k in ks) + '</ul></div>\n'
a = s.index(f'<h2>{g}. sınıf matematik konuları</h2>'); b = s.index('<h2>Soru bankası</h2>')
s2 = s[:a] + ic + s[b:]
open(p, 'w', encoding='utf-8').write(s2)
json.dump(dict(kuru=False, yeni=[], guncelle=[dict(yol=f'/p/{g}-sinif-matematik.html', dosya=p, eski_sha=eski_sha)]), open('blogger/ekler/yeni.json', 'w'), ensure_ascii=False, indent=1)
print(p, 'güncellendi')
