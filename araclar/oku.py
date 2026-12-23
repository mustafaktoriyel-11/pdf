"""Salt okuma: verilen Blogger sayfasını günlüğe basar."""
from blogger import erisim_anahtari, _sayfa_bul
YOL = "/p/mustafa-gokdemir.html"
s = _sayfa_bul(erisim_anahtari(), YOL); print("SAYFABAS"); print(s["content"]); print("SAYFASON")
