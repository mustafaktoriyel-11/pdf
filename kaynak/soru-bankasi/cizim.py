# Tek çizim düzeni: renkler CSS sınıflarından gelir, gece modu kendiliğinden çalışır.
def _n(v): return str(v).replace('-','−')
def grafik(x,y,cizgiler,noktalar=(),ux=None,uy=None,izgara=True,tikx=None,tiky=None,kesik=(),alt='Grafik',yazi=()):
    x0,x1=x;y0,y1=y; ux=ux or min(30,300/(x1-x0)); uy=uy or ux
    W=(x1-x0)*ux+44; H=(y1-y0)*uy+40
    X=lambda a:round(18+(a-x0)*ux,1); Y=lambda b:round(24+(y1-b)*uy,1)
    o=[f'<svg class="mfs-g" viewBox="0 0 {W:g} {H:g}" style="max-width:{W*1.12:.0f}px" role="img" aria-label="{alt}">']
    if izgara:
        d=''.join(f'M{X(i)} {Y(y0)}V{Y(y1)}' for i in range(x0,x1+1))+''.join(f'M{X(x0)} {Y(j)}H{X(x1)}' for j in range(y0,y1+1))
        o.append(f'<path class="iz" d="{d}"/>')
    ex,ey=X(x1)+14,Y(y1)-14
    o.append(f'<path class="ek" d="M{X(x0)-6} {Y(0)}H{ex}M{X(0)} {Y(y0)+6}V{ey}"/><path class="ok" d="M{ex+6} {Y(0)}l-8 -4v8zM{X(0)} {ey-6}l-4 8h8z"/>')
    for a in kesik: o.append('<path class="ks" d="M%s %sL%s %s"/>'%(X(a[0]),Y(a[1]),X(a[2]),Y(a[3])))
    for s,p in cizgiler: o.append(f'<polyline class="{s}" points="'+' '.join(f'{X(a)},{Y(b)}' for a,b in p)+'"/>')
    tx=range(x0,x1+1) if tikx is None else tikx; ty=range(y0,y1+1) if tiky is None else tiky
    for i in tx:
        if i: o.append(f'<text class="tk" x="{X(i)}" y="{Y(0)+14}" text-anchor="middle">{_n(i)}</text>')
    for j in ty:
        if j: o.append(f'<text class="tk" x="{X(0)-6}" y="{Y(j)+4}" text-anchor="end">{_n(j)}</text>')
    o.append(f'<text class="tk" x="{X(0)-6}" y="{Y(0)+14}" text-anchor="end">0</text><text class="ad" x="{ex}" y="{Y(0)-9}" text-anchor="middle">x</text><text class="ad" x="{X(0)+11}" y="{ey+5}">y</text>')
    for a,b,t,dx,dy,an in noktalar:
        o.append(f'<circle class="nk" cx="{X(a)}" cy="{Y(b)}" r="4.2"/>')
        if t: o.append(f'<text class="et" x="{X(a)+dx}" y="{Y(b)+dy}" text-anchor="{an}">{_n(t)}</text>')
    for a,b,t,c in yazi: o.append(f'<text class="et {c}" x="{X(a)}" y="{Y(b)}" text-anchor="middle">{t}</text>')
    return ''.join(o)+'</svg>'
G=grafik
SEKIL={
'9-0123':G((-5,3),(-4,2),[('f1',[(-5,0),(-2,-3),(3,2)])],[(-2,-3,'(-2, -3)',0,20,'middle'),(0,-1,'(0, -1)',9,6,'start')],izgara=False,tikx=[],tiky=[],alt='Tepe noktası (−2, −3) olan, y eksenini (0, −1) noktasında kesen V biçimli grafik'),
'9-0235':G((-3,7),(-4,3),[('f1',[(-2,1),(2,-3),(6,1)])],alt='Tepe noktası (2, −3) olan, kolları yukarı bakan V biçimli grafik'),
'9-0237':G((-4,6),(-1,5),[('f1',[(-3,0),(1,4),(5,0)])],alt='Tepe noktası (1, 4) olan, kolları aşağı bakan ters V biçimli grafik'),
'9-0346':G((-3,7),(-2,5),[('f1',[(-3,-2),(2,3),(7,-2)])],alt='Tepe noktası (2, 3) olan, kolları aşağı bakan ters V biçimli grafik'),
'9-0041':G((-1,6),(-1,5),[('f1',[(-1,4),(2,1),(6,5)])],[(2,1,'(2, 1)',0,20,'middle'),(0,3,'(0, 3)',10,4,'start')],izgara=False,tikx=[],tiky=[],alt='Tepe noktası (2, 1) olan, y eksenini (0, 3) noktasında kesen V biçimli grafik'),
'9-0126':G((-2,7),(-3,5),[('f1',[(-.5,5),(3,-2),(6.5,5)])],[(3,-2,'(3, -2)',0,20,'middle'),(0,4,'(0, 4)',10,5,'start')],izgara=False,tikx=[],tiky=[],alt='Tepe noktası (3, −2) olan, y eksenini (0, 4) noktasında kesen V biçimli grafik'),
'9-0238':G((-4,4),(-3,4),[('f1',[(-4,4),(0,0),(4,4)]),('f2',[(-4,1),(-1,-2),(4,3)])],[(-1,-2,'A',0,20,'middle')],yazi=[(-1.9,3.5,'y = |x|','c1'),(3.55,1.55,'g','c2')],alt='Tepesi (0, 0) olan y=|x| grafiği ile tepesi A(−1, −2) olan g grafiği'),
'9-0239':G((-4,2),(-4,2),[('f1',[(-3.5,2),(-1,-3),(1.5,2)])],ux=34,alt='Tepe noktası (−1, −3) olan, (−3, 1) ve (1, 1) noktalarından geçen V biçimli grafik'),
'9-0240':G((-2,4),(-6,6),[('f1',[(-1,-6),(3,6)])],ux=36,uy=19,tiky=[-6,-3,3,6],alt='(0, −3), (1, 0) ve (3, 6) noktalarından geçen doğru'),
'9-0242':G((-4,6),(-3,6),[('f1',[(-3,6),(1,-2),(5,6)])],ux=28,alt='Tepe noktası (1, −2) olan, (0, 0) ve (2, 0) noktalarından geçen V biçimli grafik'),
'9-0376':G((-2,6),(-1,5),[('f1',[(-2,5),(2,1),(6,5)])],[(2,1,'',0,0,'middle')],alt='Tepe noktası (2, 1) olan, kolları yukarı bakan V biçimli grafik'),
'9-0128':G((-1,7),(-4,3),[('f1',[(-.5,3),(3,-4),(6.5,3)]),('f2',[(-1,-2),(3,2),(7,-2)])],[(1,0,'A',-10,-9,'middle'),(5,0,'B',11,-9,'middle')],izgara=False,tikx=[],tiky=[],yazi=[(5.7,2.5,'f','c1'),(7,-1.2,'g','c2')],alt='f ve g grafikleri x ekseni üzerindeki A ve B noktalarında kesişiyor'),
'9-0244':G((-3,9),(-1,7),[],[(-2,6,'A',0,-10,'middle'),(8,6,'B',0,-10,'middle')],kesik=[(-2,6,8,6),(-2,0,-2,6),(8,0,8,6)],tikx=[-2,8],tiky=[6],alt='Aynı yükseklikteki A(−2, 6) ve B(8, 6) noktaları'),
'9-0349':G((-2,8),(-1,10),[('f1',[(-2,9),(3,4),(8,9)])],[(3,4,'',0,0,'middle'),(0,7,'',0,0,'middle')],ux=24,izgara=False,tikx=[3],tiky=[7],kesik=[(3,0,3,4)],alt='Tepe noktasının apsisi 3 olan, y eksenini 7 noktasında kesen V biçimli grafik'),
'9-0236':'<table class="mfs-t"><tr><th>x</th><td>−2</td><td>−1</td><td>0</td></tr><tr><th>m(x)</th><td>−2</td><td>−3</td><td>−2</td></tr></table>',
'9-0605':'<ol class="mfs-a"><li>x ← −3, T ← 0</li><li>x ≤ 5 olduğu sürece tekrarla:</li><li class="ic">T ← T + |x − 1| + 2</li><li class="ic">x ← x + 2</li><li>T değerini yaz</li></ol>',
}
OZET=G((-1,6),(-1,5),[('f1',[(-1,5),(2.5,1.5),(6,5)])],[(2.5,1.5,'tepe (a, b)',0,21,'middle')],izgara=False,tikx=[],tiky=[],kesik=[(2.5,1.5,2.5,5)],yazi=[(3.45,4.75,'x = a','')],alt='f(x)=|x−a|+b grafiği: tepe noktası (a, b), simetri ekseni x=a')
