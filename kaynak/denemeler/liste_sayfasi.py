"""Kapaklı deneme listesi. python3 kaynak/denemeler/liste_sayfasi.py CIKTI_KLASORU  -> tyt- ve ayt-matematik-denemeleri.html"""
import sys
S='https://www.mustafaktoriyel.com'; C=sys.argv[1]
STIL='''.mfdl{margin:0}
.mfdl h2{margin:26px 0 12px}
.mfdl .mfdl-g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.mfdl a.mfdl-k{display:block;text-decoration:none;color:var(--baslik);text-align:center}
.mfdl .mfdl-k img{display:block;width:100%;height:auto;aspect-ratio:210/297;object-fit:cover;border-radius:10px;border:1px solid var(--kenar);box-shadow:var(--golge);margin:0}
.mfdl .mfdl-k b{display:block;margin:9px 0 0;font-size:16px;line-height:1.3}
.mfdl .mfdl-k:hover img{border-color:var(--link)}
.mfdl a:focus-visible{outline:3px solid var(--turuncu);outline-offset:3px;border-radius:10px}
.mfdl .mfdl-n{margin:26px 0 0;font-size:16px;color:var(--metin2)}
@media(max-width:480px){.mfdl .mfdl-g{gap:10px}.mfdl .mfdl-k img{border-radius:7px}.mfdl .mfdl-k b{margin-top:7px;font-size:15px}}'''
def bolum(t): return f'<h2>{t.upper()}</h2>\n<div class="mfdl-g">\n'+''.join(f'<a class="mfdl-k" href="{S}/2026/12/{t}-matematik-denemesi-{n}.html"><img src="https://pdf.mustafaktoriyel.com/kapak/{t}-matematik-deneme-{n}.webp" alt="{t.upper()} Matematik Denemesi {n} kapağı" width="496" height="702" loading="lazy"><b>Deneme {n}</b></a>\n' for n in(1,2,3))+'</div>\n'
for t,d in(('tyt','ayt'),('ayt','tyt')):
    open(f'{C}/{t}-matematik-denemeleri.html','w',encoding='utf-8').write(f'''<!-- mf-deneme-sayfasi -->
<style>
{STIL}
</style>
<div class="mfdl">
<p>Ücretsiz, 40 soruluk denemeler. Kapağa dokun, PDF’i çöz, optik formda netini gör.</p>
{bolum(t)}{bolum(d)}<p class="mfdl-n">Netini puana çevir: <a href="{S}/p/yks-puan-hesaplama.html">YKS puan hesaplama</a></p>
</div>
''')
