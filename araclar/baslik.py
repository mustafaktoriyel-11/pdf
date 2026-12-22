#!/usr/bin/env python3
"""Yalnız yazı BAŞLIĞI günceller (içerik, etiket, adres değişmez). blogger.py yardımcılarını kullanır.
Liste: {"kuru": bool, "yazilar": [{"yol", "eski", "yeni"}]}.
Önce bütün yazılar okunur; canlı başlık ne "eski" ne "yeni" ise hiçbir şey yazılmadan durur.
Geri dönüş: eski/yeni alanlarını yer değiştirip yeniden çalıştır."""
import json, sys, time
from blogger import _env, erisim_anahtari, istek

with open(sys.argv[1], encoding="utf-8") as f:
    c = json.load(f)
a = erisim_anahtari(); bid = _env("BLOGGER_BLOG_ID"); plan = []; hata = 0
for x in c["yazilar"]:
    y = istek(f"/blogs/{bid}/posts/bypath", a, path=x["yol"])
    if " ".join(y["title"].split()) not in (x["eski"], x["yeni"]):  # fazladan boşluk farkı önemsiz
        print(f"BEKLENMEYEN {x['yol']}: {y['title']!r}"); hata += 1
    elif y["title"] == x["yeni"]: print("ZATEN", x["yol"])
    else: plan.append((y, x)); print("HAZIR", x["yol"])
if hata: sys.exit(f"HATA: {hata} beklenmeyen başlık, hiçbir şey yazılmadı.")
if c.get("kuru", True):
    print(f"KURU: {len(plan)} başlık değişecekti."); sys.exit(0)
n = 0
for y, x in plan:
    r = istek(f"/blogs/{bid}/posts/{y['id']}", a, "PATCH", {"title": x["yeni"]})
    ok = (r.get("title") == x["yeni"] and r.get("url") == y["url"]
          and r.get("content") == y.get("content") and sorted(r.get("labels", [])) == sorted(y.get("labels", [])))
    print("TAMAM" if ok else "FARK", r.get("url"), "|", r.get("title"))
    if not ok: sys.exit("HATA: beklenmeyen fark, durduruldu.")
    n += 1; time.sleep(1)
print(f"BITTI: {n} başlık güncellendi.")
