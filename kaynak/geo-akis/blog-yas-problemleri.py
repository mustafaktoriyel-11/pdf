"""TYT Yaş Problemleri: yazı html'i, is json'u, kapak çizimi ve kapak kaydı.
Kullanım (depo kökünden): PYTHONDONTWRITEBYTECODE=1 python3 kaynak/geo-akis/blog-yas-problemleri.py ; python3 araclar/gorsel.py tyt-yas-problemleri
Metin ağırlıklı yazı: tablolar HTML, ayrıca şekil görseli yok."""
import os,json,re,subprocess
KOK=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
AD='tyt-yas-problemleri'
BASLIK='Yaş Problemleri: Yaş Farkı, Kat–Oran Tablosu ve 30 Soru'
assert len(BASLIK)<=65
W='https://www.mustafaktoriyel.com'
P='https://pdf.mustafaktoriyel.com'

# ---------- örnek ve tablo denetimleri ----------
assert 81+4*3==93 and 93+4*5==113                                   # örnek 1
assert [(5*k,7*k) for k in range(1,40) if 5*(5*k-6)==3*(7*k-6)]==[(15,21)]  # örnek 2
assert [(x,y) for x in range(100) for y in range(x) if x-y==y-5 and x+y==43]==[(27,16)]  # örnek 3
assert 15-9==25-19==6

def tablo(bas,satirlar):
    h='padding:7px 10px;border:1px solid #c3e4d3'
    return ('<table style="margin:12px auto;border-collapse:collapse;text-align:center;max-width:100%">'
        '<tr>'+''.join(f'<th style="{h};background:#dcf1e6;color:#0f5c3a">{a}</th>' for a in bas)+'</tr>'
        +''.join('<tr>'+''.join(f'<td style="{h}">{a}</td>' for a in s)+'</tr>' for s in satirlar)+'</table>')
def pdf(tur,ad):
    return f'<div class="mf-pdf" data-pdf="{AD}-{tur}"><a href="{P}/k/{AD}-{tur}/">Yaş Problemleri – {ad} (PDF)</a></div>'
def ex(n,s,c,r):
    return f'<h3>Örnek {n}</h3>\n<p><strong>Soru:</strong> {s}</p>\n<p><strong>Çözüm:</strong> {c}</p>\n<p><strong>Sonuç:</strong> {r}</p>\n'

Y=f'''<p style="text-align:center"><a href="{P}/k/{AD}-konu-ozeti/"><img src="{P}/gorsel/{AD}.jpg" alt="Yaş problemleri konu özeti ve 30 soruluk test" width="1200" height="630" style="width:100%;max-width:720px;height:auto;border-radius:16px" /></a></p>
<p>Yaş sorusunda ilk iş, cümlenin hangi zamanı anlattığını bulmaktır: bugün mü, geçmiş mi, gelecek mi? Herkesin yaşını aynı zamana göre yazdığında denklem kendiliğinden çıkar. Aşağıda konu özeti PDF'i, 30 soruluk yeni nesil test ve üç çözümlü örnek var.</p>

{pdf("konu-ozeti","Konu Özeti")}
{pdf("yeni-nesil-test","Yeni Nesil Test")}

<h2>Geçmiş ve gelecek</h2>
<p>Bugünkü yaşa <strong>x</strong> de. Geçmişe giderken çıkar, geleceğe giderken ekle: t yıl önceki yaş <strong>x − t</strong>, t yıl sonraki yaş <strong>x + t</strong> olur. "5 yıl önceki yaşının 3 katı" ifadesi 3(x − 5) diye yazılır; 3x − 5 değil.</p>

<h2>Yaşlar toplamı</h2>
<p>Herkes aynı anda büyür. Bu yüzden n kişinin yaşları toplamı t yılda <strong>n · t</strong> değişir. Üç kişinin toplamı T ise 5 yıl sonra T + 15 olur.</p>

<h2>Yaş farkı hiç değişmez</h2>
<p>İki kişi birlikte yaşlandığı için aradaki fark sabit kalır. Oran ise zamanla değişir.</p>
{tablo(['','Bugün','10 yıl sonra'],[['Abla','15','25'],['Kardeş','9','19'],['<strong>Fark</strong>','<strong>6</strong>','<strong>6</strong>'],['Oran','15 / 9','25 / 19']])}
<p>Soruda fark verilmişse ya da bulunabiliyorsa <strong>önce onu yaz</strong>.</p>

<h2>Kat ve oran</h2>
<p>"Katı" hangi zaman için söylendiyse o zamanın yaşlarını kullan. Oran verildiyse yaşlara <strong>3k, 5k</strong> gibi değerler ver; yıl ekleyip çıkarırken k'nin yanına ekle.</p>
{tablo(['Cümle','Matematik'],[['Anne, kızının 3 katı yaşında','kız x, anne 3x'],['5 yıl sonra 2 katı olacak','<span style="white-space:nowrap">3x + 5 = 2(x + 5)</span>'],['Yaşların oranı 3 / 5','3k ve 5k']])}

<h2>"Ben senin yaşındayken"</h2>
<p>Bu cümlede iki zaman vardır. Büyüğün bugünkü yaşı x, küçüğünki y olsun. "Ben senin yaşındayken sen a yaşındaydın" denirse iki zamanı tabloya yaz:</p>
{tablo(['','O zaman','Bugün'],[['Büyük','y','x'],['Küçük','a','y']])}
<p>Fark iki sütunda da aynıdır: <strong>x − y = y − a</strong>. "Sen benim yaşıma geldiğinde ben b olacağım" cümlesinde ise <strong>x − y = b − x</strong> yazılır.</p>

<h2>Doğum yılı</h2>
<p><strong>Yaş = bulunulan yıl − doğum yılı.</strong> Doğum yılı küçük olan daha büyüktür. Sorulan yılda henüz doğmamış biri varsa ona eksi yaş yazma ve toplama katma.</p>

<h2>Aile ve yaş ortalaması</h2>
<p>Ortalama verildiyse önce toplamı bul: <strong>toplam = ortalama · kişi sayısı</strong>. Gruba kimse katılmaz ve gruptan kimse ayrılmazsa, t yıl sonra ortalama da t artar. Toplam ise n · t artar.</p>

<h2>Sık tuzaklar</h2>
<ul>
<li>Zaman geçerken yalnız bir kişiyi büyütme; <strong>herkese</strong> aynı yılı ekle.</li>
<li>Bulduğun t bir süredir. Soru yaş istiyorsa <strong>t'yi yaşa ekle</strong>.</li>
<li>Toplamda <strong>kişi sayısını</strong> unutma.</li>
<li>Yaş farkı tek bir yaşa değil, <strong>iki yaşın farkına</strong> eşittir.</li>
</ul>

<h2>Çözümlü örnekler</h2>

{ex(1,"Dört kişilik bir ekibin 3 yıl önceki yaşları toplamı 81'dir. Bugünden kaç yıl sonra bu toplam 113 olur?","Bugünkü toplam 81 + 4 · 3 = 93 olur. t yıl sonra 93 + 4t = 113, buradan t = 5.","5 yıl sonra")}
{ex(2,"Oya ile Tuna'nın bugünkü yaşlarının oranı 5 / 7'dir. 6 yıl önce bu oran 3 / 5 idi. Tuna bugün kaç yaşındadır?","Yaşlar 5k ve 7k olsun. (5k − 6) / (7k − 6) = 3 / 5, buradan 25k − 30 = 21k − 18 ve k = 3.","7k = 21")}
{ex(3,"Selim, kuzenine “Ben senin yaşındayken sen 5 yaşındaydın.” diyor. İkisinin bugünkü yaşları toplamı 43 ise Selim kaç yaşındadır?","Selim x, kuzeni y olsun. Fark sabit olduğundan x − y = y − 5, yani x = 2y − 5. x + y = 43 denkleminden y = 16 ve x = 27.","27")}
<h2>Nasıl çalışmalısın?</h2>
<ol>
<li>Özetteki her kutuda kuralı oku, örneği çözümü kapatarak çöz.</li>
<li>Yukarıdaki üç örneği çözümü kapatarak çöz, sonra karşılaştır.</li>
<li>30 soruluk testi 50 dakika süre tutarak çöz.</li>
<li>Yanlış yaptığın soruda hangi zamanı karıştırdığını bul, sonra kısa çözüme bak.</li>
</ol>

<h2>Sık sorulan sorular</h2>

<h3>Bilinmeyeni kime vermeliyim?</h3>
<p>Genellikle en küçük kişinin ya da sorulan kişinin bugünkü yaşına x demek işlemi kısaltır.</p>

<h3>Yaş farkı gerçekten her zaman aynı mı?</h3>
<p>Evet. İki kişi de aynı sürede aynı kadar büyür. Değişen, yaşların oranıdır.</p>

<h3>Her yaş sorusunda tablo çizmek gerekir mi?</h3>
<p>Hayır. Tek zaman varsa doğrudan denklem yaz. İki ya da daha çok zaman varsa tablo karışıklığı önler.</p>

<!-- mf-ilgili -->
<h2>Yaş Problemleri öncesinde ne çalışmalı?</h2>
<p><strong>Önce bunları bil:</strong></p>
<ul>
<li><a href="{W}/2026/11/denklem-cozme-konu-ozeti-ve-30-yeni.html">Denklem Çözme</a>: cümleyi denkleme çevirmenin temeli</li>
<li><a href="{W}/2026/11/oran-orant-konu-ozeti-30-yeni-nesil-soru.html">Oran Orantı</a>: 3k, 5k ile yaş oranı soruları</li>
</ul>
<p>Bütün konuları sırayla görmek için <a href="{W}/p/yks.html">TYT–AYT konu listesine</a> bakabilirsin.</p>
'''
open(f'{KOK}blogger/yazilar/{AD}.html','w',encoding='utf-8').write(Y)
json.dump({"title":BASLIK,"adres_basligi":BASLIK.replace('ı','i').replace('İ','I'),"labels":["Yaş Problemleri","Matematik","TYT"],"content_dosya":f"blogger/yazilar/{AD}.html","yayinla":True},open(f'{KOK}blogger/yeni/{AD}.json','w',encoding='utf-8'),ensure_ascii=False)

# ---------- kapak: iki zamanda aynı yaş farkı ----------
def yazi(x,y,m,r,b,a=700):return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{b}" font-weight="{a}" fill="{r}">{m}</text>'
TABAN,K=262,8   # 1 yaş = 8 birim
o=f'<line x1="14" y1="{TABAN}" x2="406" y2="{TABAN}" stroke="#14291f" stroke-width="2.5"/>'
for x0,zaman,abla,kardes in ((40,'Bugün',15,9),(232,'10 yıl sonra',25,19)):
    for x,yas,renk in ((x0,abla,'#0f5c38'),(x0+80,kardes,'#4cbf83')):
        o+=f'<rect x="{x}" y="{TABAN-K*yas}" width="62" height="{K*yas}" rx="5" fill="{renk}"/>'+yazi(x+31,TABAN-12,yas,'#fff',24)
    ust,alt=TABAN-K*abla,TABAN-K*kardes
    o+=(f'<rect x="{x0+80}" y="{ust}" width="62" height="{alt-ust}" rx="5" fill="#FFF1E2" stroke="#FF8A1F" stroke-width="3" stroke-dasharray="7 5"/>'
        +yazi(x0+111,(ust+alt)/2+9,'6','#C25A00',27,900)+yazi(x0+71,292,zaman,'#14291f',19))
open(f'{KOK}kaynak/gorsel/cizim/{AD}.svg','w',encoding='utf-8').write(f'<svg viewBox="0 0 420 300" width="420" height="300" font-family="R">{o}</svg>')
j=KOK+'kaynak/gorsel/konular.json'
kayit={"ad":AD,"etiket":"TYT Matematik","baslik":"Yaş Problemleri","alt":"<b>Konu Özeti</b> + 30 Yeni Nesil Soru","formul":"Yaş farkı hiç değişmez","tema":"yesil"}
if not any(k['ad']==AD for k in json.load(open(j,encoding='utf-8'))):
    s=open(j,encoding='utf-8').read().rstrip();assert s.endswith(']')
    open(j,'w',encoding='utf-8').write(s[:-1].rstrip()+',\n'+'\n'.join(' '+l for l in json.dumps(kayit,ensure_ascii=False,indent=1).split('\n'))+'\n]\n')
json.load(open(j,encoding='utf-8'))
print(len(re.sub('<[^>]+>',' ',Y).split()),'sözcük')
