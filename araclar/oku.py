"""Salt okuma: YKS sayfasını günlüğe basar, yazıların canlı=depo durumunu yazar."""
from blogger import _env, erisim_anahtari, _sayfa_bul, _sayfalar
import glob, os
a = erisim_anahtari(); bid = _env("BLOGGER_BLOG_ID")
print("YKSBAS"); print(_sayfa_bul(a, "/p/yks.html")["content"]); print("YKSSON")
D = {open(f, encoding="utf-8").read().strip(): os.path.basename(f) for f in glob.glob("blogger/yazilar/*.html")}
for y in _sayfalar(f"/blogs/{bid}/posts", a, fetchBodies="true", status="live"):
    print("CANLI|", y["url"].split(".com")[1], "|", D.get(y["content"].strip(), "FARKLI"), "|", y["title"])
