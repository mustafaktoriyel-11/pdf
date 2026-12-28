"""Modüldeki $...$ yazımını düz HTML'ye çevirir. Tanımadığı komutta hata verir (sessizce bozuk yazı üretmez)."""
import sys as _s,os as _o; _s.path.insert(0,_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'..','ortak')); from sinir import ust_alt
import re,html
REL={r'\le':'≤',r'\leq':'≤',r'\ge':'≥',r'\geq':'≥',r'\ne':'≠',r'\neq':'≠',r'\in':'∈',r'\notin':'∉',r'\to':'→',r'\leftarrow':'←',r'\leftrightarrow':'↔',r'\Leftrightarrow':'⇔',r'\Rightarrow':'⇒',r'\sim':'∼',r'\cong':'≅',r'\approx':'≈',r'\equiv':'≡',r'\parallel':'∥',r'\perp':'⊥',r'\subset':'⊂',r'\subseteq':'⊆','=':'=','<':'&lt;','>':'&gt;',':':':'}
BIN={'+':'+','-':'−','*':'∗',r'\cdot':'·',r'\times':'×',r'\div':'÷',r'\pm':'±',r'\cup':'∪',r'\cap':'∩',r'\setminus':'∖',r'\triangle':'△',r'\oplus':'⊕',r'\circ':'∘',r'\vee':'∨',r'\wedge':'∧',r'\land':'∧',r'\lor':'∨',r'\lnot':'¬',r'\neg':'¬'}
ORD={r'\pi':'π',r'\angle':'∠',r'\ell':'ℓ',r'\bigstar':'★',r'\bigcirc':'○',r'\alpha':'α',r'\beta':'β',r'\gamma':'γ',r'\theta':'θ',r'\varphi':'φ',r'\Delta':'Δ',r'\infty':'∞',r'\dots':'…',r'\ldots':'…',r'\cdots':'⋯',r'\square':'□',r'\varnothing':'∅',r'\emptyset':'∅',r'\%':'%'}
FN={r'\sin':'sin',r'\cos':'cos',r'\tan':'tan',r'\cot':'cot',r'\log':'log',r'\ln':'ln',r'\arcsin':'arcsin',r'\arccos':'arccos',r'\arctan':'arctan',r'\min':'min',r'\max':'max'}
BB=dict(R='ℝ',N='ℕ',Z='ℤ',Q='ℚ',C='ℂ')
TK=re.compile(r"\\text\{[^{}]*\}|\\[A-Za-z]+|\\.|\d+(?:\{,\}\d+)*|\s+|.",re.S)
class _P:
    def __init__(s,t): s.t=[x for x in TK.findall(t) if not x.isspace()]; s.i=0; s.ham=t
    def bak(s): return s.t[s.i] if s.i<len(s.t) else None
    def al(s): s.i+=1; return s.t[s.i-1]
    def arg(s,kucuk=False):
        c=s.al()
        if c=='{': r=s.liste('}',kucuk); s.i+=1; return r
        if c.isdigit() and len(c)>1: s.i-=1; s.t[s.i]=c[1:]; return c[0]
        if c.startswith('\\') : s.i-=1; return s.atom(kucuk)[1]
        return s.cevir(c)[1]
    def cevir(s,c):
        if c in REL: return 'rel',REL[c]
        if c in BIN: return 'bin',BIN[c]
        if c in ORD: return 'ord',ORD[c]
        if c in FN: return 'fn',FN[c]
        if re.fullmatch(r'[a-zçğışöü]',c): return 'ord',f'<i>{c}</i>'
        if c in '([' : return 'ac',c
        if c in ')]' : return 'ka',c
        if c in ',;' : return 'pun',c
        if c=="'": return 'ord','′'
        if c.startswith('\\') or c in '^_&#~': raise ValueError(f'bilinmeyen {c!r}: {s.ham}')
        return 'ord',html.escape(c.replace('{,}',','),quote=False)
    def atom(s,k):
        c=s.al()
        if c=='{':
            if s.t[s.i:s.i+2]==[',','}']: s.i+=2; return 'ord',','
            r=s.liste('}',k); s.i+=1; return 'ord',r
        if c in(r'\dfrac',r'\frac',r'\tfrac'): a=s.arg(k); b=s.arg(k); return 'ord',f'<span class="mfs-k"><span>{a}</span><span>{b}</span></span>'
        if c==r'\binom': a=s.arg(k); b=s.arg(k); return 'ord',f'\x03(\x04<span class="mfs-k bn"><span>{a}</span><span>{b}</span></span>\x03)\x04'
        if c==r'\displaystyle': return 'bos',''
        if c==r'\sqrt':
            n=''
            if s.bak()=='[':
                s.i+=1; n=f'<sup class="kd">{s.liste("]",True)}</sup>'; s.i+=1
            a=s.arg(k); return 'ord',f'<span class="mfs-kk{" by" if "mfs-k\"" in a else ""}">{n}<b>√</b><span>{a}</span></span>'
        if c==r'\mathbb': return 'ord',BB[re.sub('<[^>]+>','',s.arg())]
        if c.startswith(r'\text{'): return 'ord',html.escape(c[6:-1],quote=False)
        if c==r'\widehat':
            a=re.sub('<[^>]+>','',s.arg()); j=len(a)//2; return 'ord',a[:j+1]+'\u0302'+a[j+1:]
        if c==r'\overline': return 'ord',f'<span class="mfs-ust">{s.arg(k)}</span>'
        if c==r'\overrightarrow': return 'ord',f'<span class="mfs-ok"><small>→</small><span>{s.arg(k)}</span></span>'
        if c in(r'\int',r'\lim'):
            if s.bak()==r'\limits': s.i+=1
            u=a=''
            while s.bak() in('^','_'):
                if s.al()=='^': u=s.arg(True)
                else: a=s.arg(True)
            if c==r'\lim': return 'fn',f'<span class="mfs-lim"><span>lim</span><small>{a}</small></span>'
            return 'fn',ust_alt('∫',a,u) if u or a else '<span class="mfs-int">∫</span>'
        if c in(r'\left',r'\right',r'\big',r'\Big'):
            d=s.al(); d={r'\{':'{',r'\}':'}',r'\lvert':'|',r'\rvert':'|'}.get(d,d)
            if d=='.': return 'ord',''
            t='ac' if c==r'\left' or d in '([{' else 'ka'; return t,f'\x03{d}\x04' if c in(r'\left',r'\right') else d
        if c==r'\{': return 'ac','{'
        if c==r'\}': return 'ka','}'
        if c in(r'\lvert',r'\rvert'): return ('ac' if c[1]=='l' else 'ka'),'|'
        if c in(r'\,',r'\;',r'\ '): return 'bos','\u2009' if c==r'\,' else ' '
        if c==r'\!': return 'bos',''
        if c==r'\pmod': return 'rel',f'(mod {s.arg(True)})'
        return s.cevir(c)
    def liste(s,son,k=False,parca=None):
        o='';on='bas';acik=False; tek=sum(x=='|' for x in s.t[s.i:])%2
        while s.bak() is not None and s.bak()!=son:
            if s.bak()=='|':
                s.i+=1
                if tek and not acik and on in('ord','ka'): tur,h='rel','|'
                else: acik=not acik; tur,h=('ac','|') if acik else ('ka','|')
            elif s.bak() in('^','_'): tur,h='ord',''  # cm$^2$ gibi tabansız üs
            else: tur,h=s.atom(k)
            us=al=''
            while s.bak() in('^','_') or s.bak()=="'":
                q=s.al()
                if q=="'": h+='\u2009′' if h=='<i>f</i>' else '′'
                elif q=='^':
                    x=s.arg(True); us='' if x=='∘' else x
                    if x=='∘': h+='°'
                else: al=s.arg(True)
            if al and us: h+=f'<span class="mfs-sin"><small>{us}</small><small>{al}</small></span>'
            elif us: h+=f'<sup{" class="+chr(34)+"yk"+chr(34) if h.endswith(chr(4)) else ""}>{us}</sup>'
            elif al: h+=f'<sub>{al}</sub>'
            if tur=='bin' and on in('bas','bin','rel','ac','pun','fn'): tur='ord'
            if tur=='rel':
                if parca is not None and on!='bas' and not k and h!=':': o+='\x05'
                o+=h if k and h!='→' or on=='bas' and not k and not o else f' {h} '
                if on=='bas' and not k: o+=' '
            elif tur=='bin': o+=h if k else f' {h} '
            elif tur=='pun': o+=h+('' if k else ' ')
            elif tur=='fn':
                o+=(' ' if on in('ord','ka','fn') and not k else '\u2009' if on in('ord','ka') else '')+h
            else:
                if on=='fn' and tur=='ord' and h!='′': o+='\u2009'
                o+=h
            if tur!='bos': on=tur
        return o
UZ=lambda x:' uz' if len(re.sub('<[^>]+>','',x))>20 else ''   # uzun işlem: ortaokul sayfasında satır atlayabilir
def mat(t):
    p=_P(t); r=p.liste(None,parca=True)
    if p.i<len(p.t): raise ValueError('kapanmayan: '+t)
    b='class="mfs-k' in r and 'class="mfs-k"' in r or ' bn"' in r
    r=re.sub('\x03(.)\x04',(lambda m:f'<span class="mfs-pr">{m[1]}</span>') if b else r'\1',r)
    r=re.sub(r' +',' ',r).strip()
    p=[x.strip() for x in r.split('\x05')]; duz=re.sub('<[^>]+>','',r)
    if len(duz)>24 and len(p)>1: return ' '.join(f'<span class="m{UZ(x)}">{x}</span>' for x in p)
    return f'<span class="m{UZ(r)}">{re.sub(" +"," "," ".join(p))}</span>'
def cev(s):
    p=re.sub(r'\\?"([^"\\]*)\\?"',r'“\1”',s.replace("\\'","'")).split('$'); assert len(p)%2,s
    r='';i=0
    for i,x in enumerate(p):
        if i%2:
            ek=re.match(r"(?:['’][a-zçğıöşüA-Z]+)?[.,;:?)%]*",p[i+1])[0]; p[i+1]=p[i+1][len(ek):]
            m=mat(x); r+=m[:-7]+html.escape(ek,quote=False)+'</span>' if m.endswith('</span>') else m+html.escape(ek,quote=False)
        else:
            assert '\\' not in x,s
            r+=html.escape(x,quote=False).replace('\n','<br>')
    return r
