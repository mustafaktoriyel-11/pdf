"""Ölçülü geometri şekilleri: köşe adı dışarıda, uzunluk kendi kenarının ortasında, açı yaylı,
bir doğru parçasının TAMAMI ölçülüyorsa iki ucu çentikli ölçü çizgisi. exec ile, grafik.py adları hazırken yüklenir."""
def _tw(s,z): return len(s)*z*.66
def acgen(acilar,kenarlar,x=0,y=0):
    "İç açıları (derece) verilen dışbükey çokgen; kenarlar ilk n-2 kenar (px), kalan ikisi kapanıştan. İlk kenar sağa yatay, köşeler ekranda saat yönü tersine."
    n=len(acilar);assert len(kenarlar)==n-2 and abs(sum(acilar)-180*(n-2))<1e-9
    y_=[0]
    for a in acilar[1:]:y_.append(y_[-1]+180-a)
    d=[(math.cos(math.radians(t)),-math.sin(math.radians(t))) for t in y_]
    P=[(x,y)]
    for k,u in zip(kenarlar,d):P.append((P[-1][0]+k*u[0],P[-1][1]+k*u[1]))
    (a,b),(c,e)=d[-2],d[-1];X,Y=P[0][0]-P[-1][0],P[0][1]-P[-1][1];D=a*e-b*c;k=(X*e-Y*c)/D;m=(a*Y-b*X)/D
    assert k>5 and m>5,(k,m);P.append((P[-1][0]+k*a,P[-1][1]+k*b))
    for i in range(n):assert abs(derece(P[i],P[i-1],P[(i+1)%n])-acilar[i])<1e-6
    return P
def _icde(v,p,q,cx,cy,w,h,m=2.5):
    "yazı kutusu p-v-q kamasının içinde mi (kenarlardan m px uzakta)"
    for X in(cx-w/2,cx+w/2):
        for Y in(cy-h/2,cy+h/2):
            for a,b in((p,q),(q,p)):
                L=math.dist(v,a);ux,uy=(a[0]-v[0])/L,(a[1]-v[1])/L
                s=ux*(Y-v[1])-uy*(X-v[0]);t=ux*(b[1]-v[1])-uy*(b[0]-v[0])
                if s*(1 if t>0 else -1)<m:return False
    return True
def aci(v,p,q,s,c=CV,z=13,r=None,n=1):
    "yay + açının içine sığan yazı; (svg, yazı kutusu)"
    g=derece(v,p,q);r=r or (24 if g<35 else 19 if g<75 else 15 if g<125 else 12)
    if abs(g-90)<.01:o=da(v,p,q,9);r=9
    else:o=yay(v,p,q,r,c,n)
    if not s:return o,None
    u=[((t[0]-v[0])/math.dist(t,v),(t[1]-v[1])/math.dist(t,v)) for t in(p,q)];x,y=u[0][0]+u[1][0],u[0][1]+u[1][1];L=math.hypot(x,y);x/=L;y/=L
    w,h=_tw(s,z),z*.8;d=r+4+(abs(x)*w+abs(y)*h)/2
    while not _icde(v,p,q,v[0]+x*d,v[1]+y*d,w,h) and d<95:d+=1
    X,Y=v[0]+x*d,v[1]+y*d;return o+et(X,Y,s,c,z),(X,Y,w,h)
def kenaryaz(p,q,G,s,c=K,z=13):
    "yazı kenarın dışında, ortasında; (svg, kutu)"
    nx,ny=p[1]-q[1],q[0]-p[0];L=math.hypot(nx,ny);nx/=L;ny/=L;mx,my=(p[0]+q[0])/2,(p[1]+q[1])/2
    if nx*(mx-G[0])+ny*(my-G[1])<0:nx,ny=-nx,-ny
    w,h=_tw(s,z),z*.9;d=4+(abs(nx)*w+abs(ny)*h)/2;X,Y=mx+nx*d,my+ny*d
    return et(X,Y,s,c,z),(X,Y,w,h)
def olcu(p,q,s,off,c=CV,z=13):
    "p-q uzunluğunun TAMAMI: off px yana kaydırılmış, uçları çentikli ölçü çizgisi; yazı çizginin dış yanında. (svg, kutu)"
    L=math.dist(p,q);ux,uy=(q[0]-p[0])/L,(q[1]-p[1])/L;nx,ny=-uy*(1 if off>0 else -1),ux*(1 if off>0 else -1);k=abs(off)
    a,b=(p[0]+nx*k,p[1]+ny*k),(q[0]+nx*k,q[1]+ny*k);o=ln(a,b,c,1.4)
    for t,u in((a,p),(b,q)):o+=ln((t[0]-nx*4,t[1]-ny*4),(t[0]+nx*4,t[1]+ny*4),c,1.4)+ln((u[0]+nx*3,u[1]+ny*3),(t[0]-nx*4,t[1]-ny*4),GRI,.8,'2 3')
    w,h=_tw(s,z),z*.9;d=6+(abs(nx)*w+abs(ny)*h)/2;X,Y=(a[0]+b[0])/2+nx*d,(a[1]+b[1])/2+ny*d
    return o+et(X,Y,s,c,z),(X,Y,w,h)
def esit(p,q,n=1,c=K,t=.5):
    "eşit kenar çentiği"
    L=math.dist(p,q);ux,uy=(q[0]-p[0])/L,(q[1]-p[1])/L;mx,my=p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t;o=''
    for i in range(n):
        k=(i-(n-1)/2)*3.6;x,y=mx+ux*k,my+uy*k;o+=ln((x+uy*5,y-ux*5),(x-uy*5,y+ux*5),c,1.7)
    return o
def sekil_(P,adlar='',acilar=(),kenarlar=(),esitler=(),ek='',parca=(),dolgu='#f7f8ff',cerceve=K,z=13,pay=4,kutular=()):
    """acilar: (köşe sırası, yazı[, renk[, yay sayısı]]); kenarlar: (i, j, yazı[, renk]) dışarıya yazılır;
    esitler: (i, j, çentik sayısı); parca: hazır (svg, kutu) çiftleri (olcu, aci, kenaryaz çıktıları)."""
    n=len(P);G=(sum(p[0] for p in P)/n,sum(p[1] for p in P)/n);o=cok(P,dolgu,cerceve,2.2)+ek;B=list(kutular)
    for a in acilar:
        i,s,c,k=(tuple(a)+(0,0,CV,1)[len(a):])
        t,b=aci(P[i],P[i-1],P[(i+1)%n],s,c,z,None,k);o+=t;B.append(b)
    for e in kenarlar:
        i,j,s,c=(*e,K)[:4];t,b=kenaryaz(P[i],P[j],G,s,c,z);o+=t;B.append(b)
    for e in esitler:o+=esit(P[e[0]],P[e[1]],e[2],K,*e[3:])
    for t,b in parca:o+=t;B.append(b)
    for p,s,i in zip(P,adlar,range(n)):
        a,b=P[i-1],P[(i+1)%n];ua=((p[0]-a[0])/math.dist(p,a),(p[1]-a[1])/math.dist(p,a));ub=((p[0]-b[0])/math.dist(p,b),(p[1]-b[1])/math.dist(p,b))
        x,y=ua[0]+ub[0],ua[1]+ub[1];L=math.hypot(x,y) or 1;X,Y=p[0]+x/L*12,p[1]+y/L*12;o+=et(X,Y,s,K,z);B.append((X,Y,z*.8,z*.9))
    B=[b for b in B if b];xs=[p[0] for p in P]+[b[0]-b[2]/2 for b in B]+[b[0]+b[2]/2 for b in B];ys=[p[1] for p in P]+[b[1]-b[3]/2 for b in B]+[b[1]+b[3]/2 for b in B]
    x0,y0=min(xs)-pay,min(ys)-pay
    return svg(round(x0,1),round(y0,1),round(max(xs)+pay-x0,1),round(max(ys)+pay-y0,1),o)
def par_(a,b,g):
    "tabanı a, yan kenarı b, sol alt açısı g: A sol alt, B sağ alt, C sağ üst, D sol üst"
    X,Y=b*math.cos(math.radians(g)),b*math.sin(math.radians(g));return [(0,Y),(a,Y),(a+X,0),(X,0)]
def yam_(a,c,h,sol=None):
    s=(a-c)/2 if sol is None else sol;return [(0,h),(a,h),(s+c,0),(s,0)]
def yuks(P,s,c=YR,z=13):
    "D köşesinden tabana kesikli yükseklik + dik açı işareti + yazı; (svg, None)"
    D=P[3];F=(D[0],P[0][1]);w=_tw(s,z);return ln(D,F,c,1.8,'5 3')+da(F,D,P[1],8)+et(D[0]+6+w/2,(D[1]+F[1])/2-3,s,c,z),None
