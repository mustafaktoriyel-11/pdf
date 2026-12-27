import re,sys,math,random,os
KD=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from lib import tx,ln,rc,ci,path,pg
K,A,D,GR,TR='#7A1230','#A61E45','#4A0E1C','#B07A12','#b35f00'
src=open(KD+'/10-sinif-2-yazili-yeni/konu-ozeti.html',encoding='utf-8').read(); CO=src[src.index('<style>')+7:src.index('</style>')]
ts=open(KD+'/tyt-olasilik-yeni-nesil-test/test.html',encoding='utf-8').read(); CT=ts[ts.index('<style>')+7:ts.index('</style>')]; JS=ts[ts.rindex('<script>'):]
# 20 soru 3 sayfaya: 3+3, 4+3, 4+3
for x,y in (("adet<3){\n","adet<SIN){\n"),("var dolu=10,adet=0;","var dolu=10,adet=0,SIN=(!ilk&&c==0)?4:3;"),("adet<3&&i>=sorular.length?","adet<SIN&&i>=sorular.length?"),("if(adet<3&&i>=","if(adet<SIN&&i>=")): assert JS.count(x)==1,x; JS=JS.replace(x,y)
TEMA=f''':root{{--lacivert:{D};--mavi:{A};--zemin:#fffdfd;--kenar:#efd3da;--mz1:#fcf1f3;--mz2:#f7dfe5;--sol:#8d4a5a}}.baslik-kutusu{{background:linear-gradient(135deg,#fffdfd,#fcf1f3)}}.pg>.bas{{background:{K}!important}}.rk{{white-space:nowrap}}.rk>span{{border-top:1.2px solid;padding:0 1px;margin-left:-1px}}'''
OZ='''.pg.ilk{height:850px}.q{font-size:12.5px;line-height:20px;margin:0 0 6px}.neden,.hat{font-size:12.5px;line-height:20px}.hat b{color:#8a5a00!important}.kf{display:grid;gap:8px}.kf div{background:#fcf1f3;border:1px solid #efc6d0;border-radius:8px;text-align:center;font-weight:700;color:#4A0E1C;font-size:14px;line-height:22px;padding:6px 4px}.is .frac,.kf .frac{font-size:.88em}.q .frac,.so .frac,.hat .frac,.neden .frac{font-size:.86em}.is{font-size:14.5px!important}.so .cev{flex:none;margin-left:auto}'''
def rkk(s):   # √12, √(2−√3)
    o='';i=0
    while i<len(s):
        if s[i]=='√':
            if s[i+1]=='(':
                n=1;j=i+2
                while n: n+={'(':1,')':-1}.get(s[j],0); j+=1
                ic=rkk(s[i+2:j-1])
            else:
                j=i+1+len(re.match(r'\d+|[a-z]',s[i+1:])[0]); ic=s[i+1:j]
            o+=f'<span class="rk">√<span>{ic}</span></span>'; i=j
        else: o+=s[i]; i+=1
    return o
fr=lambda a,b:f'<span class="frac"><span>{a}</span><span>{b}</span></span>'
def soy(s): return s[1:-1] if s.startswith('(') and s.endswith(')') and '(' not in s[1:-1].replace('√(','') else s
def T(s):     # {pay|payda} -> kesir, √ -> köklü
    s=re.sub(r'\{([^{}|]*)\|([^{}|]*)\}',lambda m:'\x01'+m[1]+'\x02'+m[2]+'\x03',s); s=rkk(s)
    return re.sub('\x01(.*?)\x02(.*?)\x03',lambda m:fr(m[1],m[2]),s,flags=re.S)
def val(s):
    e=s.replace('−','-').replace('√','R').replace('π','*pi').replace(',','.'); e=re.sub(r'^\*pi','pi',e); e=re.sub(r'([-+(/])\*pi',r'\1pi',e); e=re.sub(r'R(\d+)',r'R(\1)',e); e=re.sub(r'(\d|\))R',r'\1*R',e)
    try: return float(eval(e,{'R':math.sqrt,'pi':math.pi,'__builtins__':{}}))
    except Exception: return None
def V(s):     # '-√6/2', '(√6+√2)/4'
    m=re.fullmatch(r'(-?)(.+)/(\d+)',s)
    g=lambda x:rkk(x.replace('-','−').replace('+',' + ') if not re.match(r'^-',x) else x.replace('-','−'))
    dz=lambda x:rkk(re.sub(r'(?<=[\dπ)])-',' − ',x).replace('+',' + ').replace('-','−'))
    if m and not (m[1] and '(' not in m[2] and re.search(r'[+-]',m[2])): return ('−' if m[1] else '')+fr(dz(soy(m[2])),m[3])
    return dz(s)
yak=lambda a,b:abs(a-b)<1e-9
s_=lambda d:math.sin(math.radians(d)); c_=lambda d:math.cos(math.radians(d)); t_=lambda d:math.tan(math.radians(d))
def svg(vb,b,w=None): x,y,W,H=vb; w=w or W; return f'<svg style="max-width:100%" viewBox="{x} {y} {W} {H}" width="{w}" height="{w*H/W:.0f}" xmlns="http://www.w3.org/2000/svg">{b}</svg>'
def egri(f,a,b,X,Y,c,k=2.4,n=400): return path('M'+'L'.join(f'{X(a+(b-a)*i/n):.1f} {Y(f(a+(b-a)*i/n)):.1f}' for i in range(n+1)),s=c,k=k)
def yay(cx,cy,r,a,b,c,k=2): p=lambda t:(cx+r*c_(t),cy-r*s_(t)); (x1,y1),(x2,y2)=p(a),p(b); return path(f'M{x1:.1f} {y1:.1f}A{r} {r} 0 {int(b-a>180)} 0 {x2:.1f} {y2:.1f}',s=c,k=k)
def ok(x1,y1,x2,y2,c,k=2.6):
    t=math.atan2(y2-y1,x2-x1); h=11; return ln(x1,y1,x2-6*math.cos(t),y2-6*math.sin(t),c,k)+pg([(x2,y2),(x2-h*math.cos(t-.4),y2-h*math.sin(t-.4)),(x2-h*math.cos(t+.4),y2-h*math.sin(t+.4))],c,c,1)
# ---- özet
def tahta(b,q,r): return f'<div class="tahta"><b class="tb">{b}</b><div class="q">{T(q)}</div><div class="tg">'+''.join(f'<span class="is">{T(a)}</span><span class="ac">{T(c)}</span>' for a,c in r)+'</div></div>'
def soru(n,s,c): return f'<div class="sr"><div class="so"><span><b>{n}.</b> {T(s)}</span><span class="cev">Cevap: {T(c)}</span></div><div class="alan"></div></div>'
class Ozet:
    def __init__(s,ad,ust): s.ad,s.ust,s.P=ad,ust,[]
    def sayfa(s,b,kural,fig,kf,kol,t1,t2,neden,hata,ss):
        n=len(s.P)+1; s.P.append(f'<section class="pg{" ilk" if n==1 else ""}"><div class="bas">{n}. {b}</div><div class="govde"><div class="kural">{T(kural)}</div><div class="sekil">{fig}</div>'+(f'<div class="kf" style="grid-template-columns:repeat({kol},1fr)">'+''.join(f'<div>{T(x)}</div>' for x in kf)+'</div>' if kf else '')+f'<div class="iki">{tahta(*t1)}{tahta(*t2)}</div><div class="neden"><b>Neden?</b> {T(neden)}</div><div class="hat"><b>Sık hata:</b> {T(hata)}</div><div class="sira"><b class="sb">Sıra sende</b><div class="sl">'+''.join(soru(i+1,*q) for i,q in enumerate(ss))+'</div></div></div></section>')
    def yaz(s,yol,qr):
        h=f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="tema" content="merakli"><meta name="qr" content="{qr}"><meta name="ust-yazi" content="Meraklısına • Trigonometri"><link rel="stylesheet" href="../sablon.css"><title>{s.ad} – Konu Özeti</title><style>{CO}{OZ}</style><style>{TEMA}</style></head><body><div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>Meraklısına Trigonometri<br>{s.ad}</h1><div class="alt">{s.ust}</div></div></div>'+''.join(s.P)+'</body></html>'
        for a,c in(('#1e3fd8',A),('#0b1a7a',D),('#c45e07',A),('#e8640c',A)): h=re.sub(a,c,h,flags=re.I)
        open(yol,'w',encoding='utf-8').write(h)
# ---- test
class Test:
    def __init__(s,ad,alt,no): s.ad,s.alt,s.no,s.Q=ad,alt,no,[]
    def s(s,m,dog,ans,pool,coz,fig='',ask='',ifade=False):
        """ifade=False: ans/pool sayısal yazım (V ile); dog = kodla bulunan değer"""
        if ifade:
            assert dog is True,(m,dog); assert len(set(pool+[ans]))==len(pool)+1; mk=lambda i:[T(x) for x in pool[:i]+[ans]+pool[i:4]]; okk=list(range(5)); assert len(pool)>=4
        else:
            assert yak(val(ans),dog),(m,ans,val(ans),dog); P=sorted(pool,key=val); vs=[val(x) for x in pool+[ans]]; assert len({round(v,9) for v in vs})==len(vs),(m,vs)
            lo=[x for x in pool if val(x)<val(ans)]; hi=[x for x in pool if val(x)>val(ans)]; okk=list(range(max(0,4-len(hi)),min(4,len(lo))+1)); assert okk,(m,len(lo),len(hi))
            mk=lambda i:[V(x) for x in sorted(lo[:i]+[ans]+hi[:4-i],key=val)]
        s.Q.append((T(m),fig,T(ask),okk,mk,T(coz)))
    def yaz(s,yol,qr,sure):
        R=random.Random(s.no); best=None
        for _ in range(40000):
            a=[R.choice(q[3]) for q in s.Q]; c=sum((a.count(k)-len(a)/5)**2 for k in range(5))+3*sum(a[i]==a[i+1]==a[i+2] for i in range(len(a)-2))
            if best is None or c<best[0]: best=(c,a)
            if c==0: break
        H=['ABCDE'[i] for i in best[1]]; n=len(H); print(s.ad,''.join(H)); s.H=H
        sk=lambda o:'<div class="siklar">'+''.join(f'<div class="sik"><b>{c})</b> <span>{v}</span></div>' for c,v in zip('ABCDE',o))+'</div>'
        hv=''.join(f'<div class="soru"><span class="no">{i}</span><div class="govde"><p>{q[0]}</p>{f"<div class=sekil>{q[1]}</div>" if q[1] else ""}{"<p>"+q[2]+"</p>" if q[2] else ""}{sk(q[4](best[1][i-1]))}</div></div>' for i,q in enumerate(s.Q,1))
        an=''.join('<tr>'+''.join(f'<th>{a+j+1}</th>' for j in range(10))+'</tr><tr>'+''.join(f'<td>{H[a+j]}</td>' for j in range(10))+'</tr>' for a in range(0,n,10))
        cz=''.join(f'<div class="cozum"><b>{i}. ({h})</b> {q[5]}</div>' for i,(h,q) in enumerate(zip(H,s.Q),1))
        bk=lambda k,a,b:f'<div class="baslik-kutusu{k}"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>{a}</h1><div class="alt">{b}</div></div></div>'
        h=f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="tema" content="merakli"><meta name="qr" content="{qr}"><meta name="ust-yazi" content="Meraklısına • Trigonometri"><link rel="stylesheet" href="../sablon.css"><title>{s.ad} – Test</title><style>{CT}.cozumler{{font-size:12.3px;line-height:20px}}.cozum{{margin-bottom:9px}}</style><style>{TEMA}</style></head><body><div id="bas">{bk("","Meraklısına Trigonometri<br>"+s.ad+" – Test",s.alt)}<div class="bilgi"><span>Adı Soyadı:</span><span>Sınıf:</span><span>No:</span><span>Süre: {sure} dk</span></div><div class="bolum">{s.ad.replace("i","İ").upper()} <span class="t">(Sorular 1–{n})</span></div></div><div id="havuz">{hv}</div><div id="sayfalar"></div><div class="anahtar-sayfa">{bk(" kisa","Cevap Anahtarı ve Çözümler","Meraklısına Trigonometri • "+s.ad)}<table class="anahtar">{an}</table><div class="cozumler">{cz}</div></div>{JS}'
        for a,c in(('#1e3fd8',A),('#0b1a7a',D),('#c45e07',A),('#e8640c',A)): h=re.sub(a,c,h,flags=re.I)
        open(yol,'w',encoding='utf-8').write(h)
