# MF PDF

MustaFaktoriyel konu anlatımı PDF'lerinin katalog ve görüntüleyici sitesi. GitHub Pages ile `https://pdf.mustafaktoriyel.com` adresinde yayınlanır. Derleme adımı yoktur; dosyalar olduğu gibi sunulur.

## Yapı

- `index.html`, `js/katalog.js`: katalog sayfası
- `g/index.html`, `js/goruntule.js`: PDF görüntüleyici (`g/?d=<id>`, gömme için `&gom=1`)
- `gom.js`: Blogger yazılarına PDF kartı gömen betik
- `liste.json`: katalog
- `dosya/<sınıf>/`: PDF dosyaları, `kapak/`: ilk sayfa küçük resimleri, `lib/`: pdf.js

## Yeni PDF ekleme

1. PDF'i `dosya/<sınıf>/<id>.pdf` olarak koy (örn. `dosya/12/ornek-konu.pdf`).
2. Kapağı üret:
   ```
   pdftoppm -f 1 -l 1 -r 60 -png dosya/12/<id>.pdf /tmp/kapak
   cwebp -q 80 /tmp/kapak-1.png -o kapak/<id>.webp
   ```
   (`cwebp` yoksa `convert /tmp/kapak-1.png kapak/<id>.webp` de olur.)
3. `liste.json` içindeki `pdfler` dizisine bir kayıt ekle: `id`, `baslik`, `tur`, `sinif`, `sinav`, `ders`, `unite`, `dosya`, `kapak`, `sayfa`, `boyut_kb`, `eklenme`, `bolumler`.

## Blogger'a gömme

Temaya bir kez (örn. `</body>` öncesine):

```html
<script src="https://pdf.mustafaktoriyel.com/gom.js" defer></script>
```

Yazıya, istenen yere:

```html
<div class="mf-pdf" data-pdf="ornek-konu"></div>
```

Kart kapak, başlık ve "Göz at" / "İndir" düğmelerini gösterir; "Göz at" görüntüleyiciyi yazının içinde açar. Sitenin gece modu (`html.mf-gece`) desteklenir.

## Toplu ekleme (önerilen)
1. PDF'leri GitHub'da depo köküne yükle (Add file → Upload files). Dosya adında `Test` geçen test, geçmeyen konu özeti sayılır.
2. Depo kökünde `python3 araclar/ekle.py` çalıştır: sınav/ders/konu ilk sayfadaki başlıktan okunur, dosya `dosya/<tyt|ayt|sınıf>/` altına taşınır, kapak üretilir, `liste.json` güncellenir, özet ile test eşleştirilir.
3. Eski Google Drive bağlantılarının yazılarda otomatik karta dönmesi için kayda `"drive": ["<Drive dosya kimliği>"]` eklenir. Eski id'ler `"takma"` alanında tutulur.

Katalog bağlantıları: `/?s=TYT`, `/?s=AYT`, `/?s=Yazılı`, arama için `/?q=integral`.

## Arama motoru
- `python3 araclar/sayfalar.py` her PDF için `k/<id>/` tanıtım sayfası (başlık, açıklama, schema.org LearningResource), `sitemap.xml` ve `robots.txt` üretir. `ekle.py` bunu sonunda kendiliğinden çalıştırır.
- Görüntüleyici (`/g/`) robots.txt ile taranmaya kapalı; Google tanıtım sayfalarını ve PDF dosyalarını dizinler.
- PDF'in yeni sürümü aynı konu adıyla yüklenirse adres değişmez, `guncelleme` tarihi yenilenir.
