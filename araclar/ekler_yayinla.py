"""blogger/ekler/liste.json'daki yazıları günceller, YKS sayfasının sonuna çalışma sırasını ekler.
Koruma: önce HEPSİ okunur; canlı içerik beklenen eski sürüm (sha) değilse hiçbir şey yazılmaz."""
import hashlib, json, sys, time
from blogger import _env, _sayfa_bul, erisim_anahtari, istek, koruma_eksikleri
c = json.load(open("blogger/ekler/liste.json", encoding="utf-8")); a = erisim_anahtari(); bid = _env("BLOGGER_BLOG_ID")
plan = []; hata = 0
for x in c["yazilar"]:
    y = istek(f"/blogs/{bid}/posts/bypath", a, path=x["yol"]); yeni = open(x["dosya"], encoding="utf-8").read(); e = y["content"].strip()
    if e == yeni.strip(): print("ZATEN", x["yol"]); continue
    k = koruma_eksikleri(e, yeni)
    if c.get("drive_izin"): k = [z for z in k if not z.startswith("href: https://drive.google.com/")]  # kendi PDF kartına çevrildi
    if hashlib.sha256(e.encode()).hexdigest() != x["eski_sha"] or k: print("FARKLI", x["yol"], k); hata += 1; continue
    plan.append((y, yeni)); print("HAZIR", x["yol"])
s = _sayfa_bul(a, "/p/yks.html"); ek = open("blogger/ekler/yks-sira.html", encoding="utf-8").read()
sayfa = s and "mf-sira" not in s["content"]; print("YKS", "eklenecek" if sayfa else "zaten/yok")
if hata or not s: sys.exit("HATA: hiçbir şey yazılmadı.")
if c["kuru"]: print(f"KURU: {len(plan)} yazı + {int(bool(sayfa))} sayfa"); sys.exit(0)
for y, yeni in plan:
    r = istek(f"/blogs/{bid}/posts/{y['id']}", a, "PATCH", {"content": yeni})
    ok = r["title"] == y["title"] and r["url"] == y["url"] and r["content"].strip() == yeni.strip()
    print("TAMAM" if ok else "FARK", r["url"])
    if not ok: sys.exit("HATA: durduruldu.")
    time.sleep(1)
if sayfa:
    s = _sayfa_bul(a, "/p/yks.html")  # yazmadan hemen önce taze oku
    yeni = s["content"].rstrip() + "\n" + ek; r = istek(f"/blogs/{bid}/pages/{s['id']}", a, "PATCH", {"content": yeni})
    print("TAMAM" if r["content"].strip() == yeni.strip() else "FARK", r["url"])
print(f"BITTI: {len(plan)} yazı")
