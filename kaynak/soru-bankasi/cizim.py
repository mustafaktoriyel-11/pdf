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
