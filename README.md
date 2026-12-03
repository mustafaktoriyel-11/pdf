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
