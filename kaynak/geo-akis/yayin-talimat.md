# Yayın talimatı (Sonnet yayıncı) — Mustafa bu akışı önceden onayladı, ONAY SORMA

Depo /home/user/pdf, dal claude/site-devir-14-cc2gkv. Konu brifi: /tmp/claude-0/s/238859694648/scratchpad/geo/<KONU-SLUG>/brif.md (OZET-ID, TEST-ID, konu adı, YKS etiketi).
Push hep: `git -c push.negotiate=true push -q origin claude/site-devir-14-cc2gkv claude/site-devir-14-cc2gkv:main` (önce `git fetch -q --depth=50 origin main` ve `git merge-base --is-ancestor origin/main HEAD` doğrula; değilse DUR ve raporla). Commit mesajı Türkçe, sonuna iki satır ekle:
Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_011LuUGeR7ionFXMztAmjWnm
__pycache__ dosyalarını commit'e katma (`git checkout -- araclar/__pycache__` gerekirse).

## A. PDF'leri yayınla
1. Bas: `python3 kaynak/bas.py kaynak/<OZET-ID>/konu-ozeti.html <OZET-ID>.pdf` ve `python3 kaynak/bas.py kaynak/<TEST-ID>/test.html <TEST-ID>.pdf` (depo köküne).
2. `python3 araclar/ekle.py` → çıktıdaki id'ler OZET-ID ve TEST-ID ile aynı olmalı (değilse: kök PDF'leri sil, dosya/ ve liste.json değişikliklerini geri al, ekle.py'nin coz() başlık okumasına bak, nedeni raporla; uydurma düzeltme yapma). Konu ekle.py SIRA['TYT'] listesinde olmalı (yoksa doğru yere ekle).
3. liste.json'da iki kayıt: ders "Geometri", soru 30 (test), sure_dk 50 (test), ilgili birbirini gösteriyor, `bolumler` başlık kutusundaki `.alt` listesinin TAMAMI (eksikse elle düzelt; json indent=1, sonda satır sonu). Sonra `python3 araclar/etiketle.py <OZET-ID> <TEST-ID>` ve `python3 araclar/sayfalar.py`.
4. Commit + push (yukarıdaki komut). Pages yayını: `gh api "repos/mustafaktoriyel-11/pdf/actions/runs?head_sha=$(git rev-parse HEAD)" --jq '.workflow_runs[]|"\(.name) \(.status) \(.conclusion)"'` ile "pages build and deployment" completed success olana kadar 20 sn arayla bekle (en çok 10 dk).

## B. Kapak görseli + blog yazısı
1. Yazı gövdesi `blogger/yazilar/tyt-<konu-slug>.html`: biçim örneği blogger/yazilar/tyt-dik-ucgen-ve-pisagor.html (en üstte kapak img → `https://pdf.mustafaktoriyel.com/gorsel/tyt-<konu-slug>.jpg`, link k/<OZET-ID>/; konuya özel 2–3 cümle giriş; iki `<div class="mf-pdf" data-pdf="...">`; özet başlık sırasıyla konu anlatımı; 3 özgün çözümlü örnek kolaydan zora (özet/test sayılarını kullanma, python ile doğrula); "Nasıl çalışmalısın?"; 4 SSS; sonda k/<OZET-ID>/, k/<TEST-ID>/ ve https://pdf.mustafaktoriyel.com/?s=TYT bağlantıları). 900–1300 sözcük, p/h2/h3/ul/ol, emoji yok, birinci tekil şahıs yok, doğrulanamayan iddia yok.
2. Kapak: `kaynak/gorsel/konular.json`'a öğe (ad tyt-<konu-slug>, etiket "TYT Geometri", baslik, alt "<b>Konu Özeti</b> + 30 Yeni Nesil Soru", formul (konunun simge formülü, diğer öğelerin yazımıyla), tema "turuncu"); çizim `kaynak/gorsel/cizim/tyt-<konu-slug>.svg` (viewBox 420×312, tyt-dik-ucgen-ve-pisagor.svg üslubu, ölçekli, yazı çizgiye değmez); `python3 araclar/gorsel.py tyt-<konu-slug>` → gorsel/tyt-<konu-slug>.jpg; Read ile bak.
3. Commit + push; pages yayını bitene kadar bekle (A.4 gibi).
4. `blogger/yeni/tyt-<konu-slug>.json`: {"title": "<Konu> Konu Özeti & 30 Yeni Nesil Soru", "labels": ["<YKS etiketi>", "Geometri", "TYT"], "content_dosya": "blogger/yazilar/tyt-<konu-slug>.html", "yayinla": true} — başlıkta "ı" ya da "İ" varsa ayrıca "adres_basligi": aynı başlığın ı→i, İ→I yapılmış hâli (Blogger adreste ı harfini düşürür; araç önce bu başlıkla açar, sonra başlığı düzeltir; günlükte "Başlık düzeltildi" satırını gör); `blogger/is.json` = {"kuru": false, "isler": [{"komut": "ekle", "dosya": "blogger/yeni/tyt-<konu-slug>.json"}]}. Commit + push YALNIZ dala: `git -c push.negotiate=true push -q origin claude/site-devir-14-cc2gkv` (workflow "Blogger iş listesi" çalışır). Run bitince günlükten "Yayınlandı: id=... URL" satırını al: runs?head_sha=... → `gh api repos/mustafaktoriyel-11/pdf/actions/runs/<id>/jobs --jq '.jobs[0].id'` → `gh api repos/mustafaktoriyel-11/pdf/actions/jobs/<jobid>/logs | grep -E "Yayınlandı|HATA"`. HATA varsa DUR, raporla (tekrar ekleme yapma: çift yazı olur).
5. liste.json'da iki kaydın `yazi` = URL'nin yolu (/2026/12/...html); `python3 araclar/sayfalar.py`; is.json = {"kuru": true, "isler": [{"komut": "karsilastir", "post": "<id>", "dosya": "blogger/yazilar/tyt-<konu-slug>.html"}]}; commit + push dal ve main (A'daki komut). Workflow günlüğünde "AYNI" görmelisin.

## Rapor (kısa, en çok 10 satır)
main commit'leri, id'ler, sayfa sayıları, yazı URL'si, karsilastir sonucu, sorun varsa ne.
