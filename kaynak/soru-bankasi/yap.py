import json,re,html
from cizim import SEKIL,OZET
Q={q['id']:q for q in json.load(open('9-mutlak-deger.json',encoding='utf-8'))}
del Q['9-0605'],SEKIL['9-0605']
Q['9-y001']={'id':'9-y001','s':"Sayı doğrusunda $3$ sayısına uzaklığı, $-5$ sayısına uzaklığının $3$ katı olan gerçek sayıların toplamı kaçtır?",
 'o':['$-9$','$-3$','$-12$','$-6$','$12$'],'c':2,
 'a':"Sayıya $x$ diyelim: $|x-3|=3|x+5|$. $x-3=3(x+5)$ ise $x=-9$; $x-3=-3(x+5)$ ise $x=-3$ olur. Kontrol: $-9$ için uzaklıklar $12$ ve $4$, $-3$ için $6$ ve $2$. Toplam $-9+(-3)=-12$."}
T=[('Kolay','0037 0038 0346 0124 0122 0237 0480 0235 0236 0123'),('Orta','0040 0039 0041 0044 0364 0127 0238 0043 0118 0712'),
   ('Orta','0242 0348 0241 0347 0125 0239 0376 0593 0240 0492'),('Zor','0215 0244 0243 0126 0349 0129 y001 0128 0042 0045')]
T=[(a,['9-'+i for i in b.split()]) for a,b in T]
assert sorted(i for _,b in T for i in b)==sorted(Q) and len(Q)==40
NB='\u00a0'
def mat(t):
    fr=[]
    def kes(m): fr.append((m[1],m[2])); return f'\x01{len(fr)-1}\x02'
    t=re.sub(r'\\d?frac\{([^{}]*)\}\{([^{}]*)\}',kes,t)
    def duz(t):
        t=re.sub(r',(?=\S)',', ',t.replace('{,}','\x03').replace(r'\,',' ')).replace('\x03',',').replace("\\'","'")
        t=re.sub(r'\\sqrt\{([^{}]*)\}|\\sqrt(\d)',lambda m:'√'+(m[1] or m[2]),t)
        for a,b in ((r'\mathbb{R}','ℝ'),(r'\infty','∞'),(r'\cap','∩'),(r'\dots','…'),(r'\cdot','·'),(r'\neq','≠'),(r'\pm','±'),(r'\ge','≥'),(r'\le','≤')): t=t.replace(a,b)
        t=t.replace('-','−'); assert '\\' not in t,t
        t=re.sub(r'\s*([=≤≥<>≠∩·])\s*',r' \1 ',t).strip()
        # ikili işlem mi, işaret mi: önceki simgeye göre
        o='';acik=False
        for i,c in enumerate(t):
            if c=='|': acik=not acik; o+='⟨' if acik else '⟩'; continue
            if c in '+−' and re.search(r'[\w)\]⟩√\x02]$',o): o+=f' {c} '; continue
            o+=c
        t=re.sub(r' +',' ',o.replace('⟨','|').replace('⟩','|')); t=html.escape(t,quote=False)
        return re.sub(r'(?<![A-Za-z&])(ax|[a-z])(?![a-z;])',r'<i>\1</i>',t)
    r=duz(t)
    r=re.sub('\x01(\\d+)\x02',lambda m:'<span class="mfs-k"><span>%s</span><span>%s</span></span>'%tuple(duz(x) for x in fr[int(m[1])]),r)
    # uzun ifadeler yalnız "=" önünden bölünsün
    p=r.split(' = '); 
    if len(re.sub('<[^>]+>','',r))>24 and len(p)>1: return '<span class="m">'+p[0]+'</span>'+''.join(' <span class="m">= '+x+'</span>' for x in p[1:])
    return f'<span class="m">{r}</span>'
def cev(s):
    s=s.replace("\\'","'"); p=s.split('$'); assert len(p)%2
    r=''.join(mat(x) if i%2 else html.escape(x,quote=False) for i,x in enumerate(p))
    return re.sub(r"(<span class=\"m\">(?:(?!</span>).)*</span>)(['’][a-zçğıöşü]+|[.,;:?)]+)",r'<span class="m">\1\2</span>',r)
sorular='';n=0
for t,(ad,ids) in enumerate(T):
    sorular+=f'<h3 class="mfs-h">Test {t+1} <span>{ad}</span></h3>\n'
    for k,i in enumerate(ids):
        q=Q[i];n+=1
        uz=max(len(x.replace('$','').replace(r'\,','').replace(r'\infty','8').replace(r'\sqrt','')) for x in q['o']); tip='kisa' if uz<=4 and '=' not in q['o'][0] else 'uzun'
        assert len(set(q['o']))==5 and ('sekil' in q)==(i in SEKIL)
        sorular+=(f'<section class="mfs-q" id="s{i}" data-t="{t}" data-c="{q["c"]}">\n<p class="mfs-n">Soru {k+1}</p>\n<div class="mfs-s">{cev(q["s"])}</div>\n'
          +(f'<div class="mfs-f">{SEKIL[i]}</div>\n' if i in SEKIL else '')
          +f'<div class="mfs-o {tip}">'+''.join(f'<button type="button" class="mfs-b"><b>{"ABCDE"[j]}</b><span>{cev(v)}</span></button>' for j,v in enumerate(q['o']))+'</div>\n'
          +'<p class="mfs-d" role="status"></p>\n'
          +f'<details class="mfs-c"><summary>Çözümü göster</summary><div>{cev(q["a"])} <strong>Cevap: {"ABCDE"[q["c"]]}</strong></div></details>\n</section>\n')
blok=open('sablon.html',encoding='utf-8').read().replace('<!--SORULAR-->',sorular).replace('<!--OZET-->',OZET)
S='https://www.mustafaktoriyel.com'
o=f'''<p>9. sınıf mutlak değer konusundan 40 çözümlü soru, 4 teste bölünmüş ve kolaydan zora sıralı. Şıkka dokun, sonucu hemen gör, takılırsan çözümü aç. Bu konu <a href="{S}/2026/12/9-sinif-matematik-1-donem-2-yazili-konu-ozeti-pdf.html">1. dönem 2. yazılının</a> da kapsamında.</p>
{blok}
<p>Konuyu baştan çalışmak istersen <a href="{S}/2026/11/mutlak-deger-konu-ozeti-30-yeni-nesil.html">mutlak değer konu anlatımına</a>, diğer konular için <a href="{S}/p/9-sinif-matematik.html">9. Sınıf Matematik</a> sayfasına bak. Her gün 5 yeni soru çözmek istersen <a href="https://odak.mustafaktoriyel.com/">MF Odak</a> uygulamasındaki Matematiğin İzinde bölümü bunun için.</p>
'''
open('../../blogger/yazilar/9-sinif-mutlak-deger-sorulari.html','w',encoding='utf-8').write(o); print(len(o)//1024,'KB')
