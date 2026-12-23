"""Salt okuma: canlı sayfaları ve yazıları (etiketleriyle) günlüğe basar."""
from blogger import _env, _sayfalar, erisim_anahtari
a = erisim_anahtari(); bid = _env("BLOGGER_BLOG_ID"); print("LISTEBAS")
for tur in ("pages", "posts"):
    for y in _sayfalar(f"/blogs/{bid}/{tur}", a, fetchBodies="false", view="ADMIN"):
        print("|".join([tur, y.get("status", "?"), y.get("url", "-"), y["title"], ",".join(y.get("labels", []))]))
print("LISTESON")
# 1798069045
