"""blogger/ekler/sayfa.json'daki Blogger SAYFASININ içeriğini günceller. Canlı içerik beklenen eski sürüm değilse yazmaz."""
import hashlib, json, sys
from blogger import _env, _sayfa_bul, erisim_anahtari, istek
c = json.load(open("blogger/ekler/sayfa.json", encoding="utf-8")); a = erisim_anahtari()
s = _sayfa_bul(a, c["yol"]); yeni = open(c["dosya"], encoding="utf-8").read()
if not s: sys.exit("HATA: sayfa yok")
baslik = c.get("baslik") or s["title"]
if s["content"].strip() == yeni.strip() and s["title"] == baslik: print("ZATEN"); sys.exit(0)
if hashlib.sha256(s["content"].strip().encode()).hexdigest() != c["eski_sha"]: sys.exit("HATA: canlı içerik değişmiş, yazılmadı")
if c["kuru"]: print("KURU: hazır"); sys.exit(0)
r = istek(f"/blogs/{_env('BLOGGER_BLOG_ID')}/pages/{s['id']}", a, "PATCH", {"title": baslik, "content": yeni})
ok = r["title"] == baslik and r["url"] == s["url"] and r["content"].strip() == yeni.strip()
print("TAMAM" if ok else "FARK", r["url"]); sys.exit(0 if ok else 1)
