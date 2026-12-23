"""Salt okuma: YKS sayfasının içeriğini günlüğe basar."""
import base64
from blogger import _sayfa_bul, erisim_anahtari
s = _sayfa_bul(erisim_anahtari(), "/p/yks.html")["content"]; b = base64.b64encode(s.encode()).decode()
print("LISTEBAS")
for i in range(0, len(b), 4000): print("B:" + b[i:i+4000])
print("LISTESON")
