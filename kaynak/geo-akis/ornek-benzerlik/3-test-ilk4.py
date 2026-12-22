import os as _os;_K=_os.environ.get('MF_KOK') or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'../../..'))+'/'
exec(open(_K+'kaynak/geo-akis/ornek-benzerlik/2-ozet-tamami.py',encoding='utf-8').read())
GR='#6f665e';Y='#333'
def dim(p,q,s,d=0,z=11.5):
    "p-q olcu cizgisi; yazi normal yonunde d uzakta (d>0: p->q yonunun solu)"
    dx,dy=q[0]-p[0],q[1]-p[1];L=math.hypot(dx,dy);nx,ny=dy/L,-dx/L
    o=ln(p,q,GR,1.2)
    for m_ in(p,q):o+=ln((m_[0]-nx*4,m_[1]-ny*4),(m_[0]+nx*4,m_[1]+ny*4),GR,1.2)
    return o+tx((p[0]+q[0])/2+nx*d,(p[1]+q[1])/2+ny*d,s,KOY,z)
def rc(x,y,w,h,f,k='',rx=0):return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}" rx="{rx}"{f" stroke=\"{k}\" stroke-width=\"1.2\"" if k else ""}/>'
def insan(x,h,renk,yon=1):
    k=h/40;p=lambda a,b:(x+a*k*yon,-b*k)
    o=ln(p(-1,16),p(-4,1),'#2b3a67',4*k)+ln(p(1,16),p(4,1),'#2b3a67',4*k)
    o+=f'<path d="M{p(-5,30)[0]:.1f} {p(0,30)[1]:.1f} Q{x:.1f} {p(0,33)[1]:.1f} {p(5,30)[0]:.1f} {p(0,30)[1]:.1f} L{p(4,15)[0]:.1f} {p(0,15)[1]:.1f} L{p(-4,15)[0]:.1f} {p(0,15)[1]:.1f} Z" fill="{renk}"/>'
    return o+f'<circle cx="{x:.1f}" cy="{-35*k:.1f}" r="{5*k:.1f}" fill="#e2b08c"/>'
def da(p,a,b,r=7):
    u=lambda q:((q[0]-p[0])/math.dist(p,q)*r,(q[1]-p[1])/math.dist(p,q)*r);A,B=u(a),u(b)
    return f'<polyline points="{p[0]+A[0]:.1f} {p[1]+A[1]:.1f} {p[0]+A[0]+B[0]:.1f} {p[1]+A[1]+B[1]:.1f} {p[0]+B[0]:.1f} {p[1]+B[1]:.1f}" fill="none" stroke="{Y}" stroke-width="1.2"/>'
# 1 sokak lambasi: 6 m, cocuk 1,5 m, golge 2 m -> 6 m
u=25;X0=50;Lm,Co,Uc=(X0,-6*u),(X0+6*u,0),(X0+8*u,0)
assert abs(1.5*u-6*u*2/8)<1e-9
s1=svg(0,-172,290,206,ln((8,0),(280,0),'#8a8178',2)+ln(Co,Uc,'#4a4a4a',6)+ln((X0,0),Lm,'#555',4)+ln((X0-7,0),(X0+7,0),'#555',6)
 +ln(Lm,Uc,'#e0a100',1.8,'5 4')+f'<circle cx="{X0}" cy="{Lm[1]}" r="8" fill="#ffd34d" stroke="#b88700" stroke-width="1.4"/>'+insan(Co[0],1.5*u,'#d2752f')
 +dim((X0-20,0),(X0-20,Lm[1]),'6 m',17)+dim((Co[0]-14,-1),(Co[0]-14,-1.5*u),'1,5 m',21)+dim((X0,14),(Co[0],14),'x',-11)+dim((Co[0],14),(Uc[0],14),'2 m',-11))
# 2 yerdeki ayna: goz 1,6 m, 2 m, 10 m -> 8 m
u=19;Ay=(74,0);K=(Ay[0]-2*u,-1.6*u);T=(Ay[0]+10*u,-8*u)
assert abs(K[1]/(2*u)-T[1]/(10*u))<1e-9
bina=rc(T[0],T[1],34,8*u,'#f3d9bd','#8a5a33')+''.join(rc(T[0]+6+13*j,T[1]+10+24*i,9,12,'#9cc3e6','#5a7fa3') for i in range(5) for j in range(2))+rc(T[0]+12,-18,10,18,'#8a5a33')
s2=svg(-24,-162,354,196,ln((8,0),(312,0),'#8a8178',2)+bina+insan(K[0]-3,1.6*u/35*40,'#127a7a')+ln((Ay[0]-10,0),(Ay[0]+10,0),'#5a9bd4',5)
 +arc(Ay,K,(0,0),17,CC)+arc(Ay,T,(300,0),17,CC)+ln(K,Ay,'#e0a100',1.8,'5 4')+ln(Ay,T,'#e0a100',1.8,'5 4')
 +dim((K[0]-17,0),(K[0]-17,K[1]),'1,6 m',22)+dim((K[0],14),(Ay[0],14),'2 m',-11)+dim((Ay[0],14),(T[0],14),'10 m',-11)+dim((T[0]+45,0),(T[0]+45,T[1]),'x',-11)+tx(Ay[0]+2,-30,'')) 
# 3 cift tarafli merdiven: 60+90, 100 -> 40
h=math.sqrt(150**2-50**2);A,B,C=(130,-h),(80,0),(180,0);D,E_=ara(A,B,.4),ara(A,C,.4);assert abs(E_[0]-D[0]-40)<1e-9
bas_=''.join(rc(ara(A,C,t)[0],ara(A,C,t)[1]-2,14,4,'#c98a4b') for t in(.2,.4,.6,.8))
nx,ny=-h/150*17,-50/150*17
o_=lambda p:(p[0]+nx,p[1]+ny)
s3=svg(0,-162,260,196,ln((20,0),(240,0),'#8a8178',2)+bas_+ln(A,B,'#c98a4b',6)+ln(A,C,'#a86a30',6)+ln(D,E_,'#1e3fd8',4)+f'<circle cx="{A[0]}" cy="{A[1]:.1f}" r="4.5" fill="#444"/>'
 +ko(A,'A',0,-13)+ko(B,'B',-13,13)+ko(C,'C',13,13)+dim(o_(D),o_(A),'60 cm',25)+dim(o_(B),o_(D),'90 cm',25)+dim((B[0],14),(C[0],14),'100 cm',-11))
# 4 nehir: 30, 10, 8 -> 24
m=4;A,B,C,D,E_=(64,-96),(64,0),(184,0),(224,0),(224,32)
assert abs(96/120-32/40)<1e-9
agac=f'<circle cx="64" cy="-110" r="14" fill="#1FA463" stroke="#127a45" stroke-width="1.2"/>'
s4=svg(0,-128,290,196,rc(50,-96,232,96,'#cfe6f7')+''.join(f'<path d="M{x} {y} q6 -5 12 0 t12 0" fill="none" stroke="#8dbfe3" stroke-width="1.5"/>' for x,y in((190,-70),(236,-44),(90,-22),(150,-80),(246,-82),(208,-22)))+ln((50,-96),(282,-96),'#7a9a5a',2.4)+ln((50,0),(282,0),'#7a9a5a',2.4)+agac
 +ln(A,B,Y,2)+ln(B,D,Y,2)+ln(D,E_,Y,2)+ln(A,E_,'#d2752f',2.4)+da(B,A,C)+da(D,C,E_)+''.join(f'<circle cx="{p[0]}" cy="{p[1]}" r="3" fill="{Y}"/>' for p in(A,B,C,D,E_))
 +ko(A,'A',25,-11)+ko(B,'B',0,14)+ko(C,'C',-3,14)+ko(D,'D',13,11)+ko(E_,'E',13,5)+dim((36,0),(36,-96),'x',11)+dim((64,29),(184,29),'30 m',-11)+dim((184,46),(224,46),'10 m',-11)+tx(212,17,'')+dim((250,0),(250,32),'8 m',16))
def soru(n,p,s,q,opt):return f'<div class="soru"><span class="no">{n}</span><p>{p}</p>{s}<p>{q}</p><div class="siklar">'+''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h,o in zip('ABCDE',opt))+'</div></div>'
Q=soru(1,'1,5 m boyundaki çocuğun gölgesi 2 m\'dir. Sokak lambası yerden 6 m yüksektedir.',s1,'Buna göre çocuk lamba direğinden kaç metre uzaktadır?',['4','5','6','7','8'])
Q+=soru(2,'Göz yüksekliği 1,6 m olan kişi, yerdeki aynada binanın tepesini görüyor. İşaretli açılar eşittir.',s2,'Buna göre binanın yüksekliği kaç metredir?',['5','6','7,5','8','9'])
Q+='<div style="break-after:column"></div>'
Q+=soru(3,'Yandan görünen merdivende |AB| = |AC|\'dir. Mavi demir çubuk yere paraleldir.',s3,'Buna göre mavi çubuk kaç santimetredir?',['36','40','45','50','60'])
Q+=soru(4,'Nehrin karşı kıyısındaki ağaç A noktasındadır. B, C, D noktaları doğrusaldır; A, C, E noktaları da doğrusaldır.',s4,'Buna göre nehrin genişliği x kaç metredir?',['12','15','18','20','24'])
ALT='Benzerlik oranı • A.A. • K.A.K. • K.K.K. • Temel orantı • Kelebek • Çevre ve alan oranı • Sık tuzaklar'
T_=f'''<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="ust-yazi" content="TYT Geometri • Üçgende Benzerlik"><meta name="qr" content="https://pdf.mustafaktoriyel.com/k/tyt-ucgende-benzerlik-yeni-nesil-test/">
<meta name="tema" content="turuncu"><link rel="stylesheet" href="../sablon.css"><link rel="stylesheet" href="../geometri.css"><title>Üçgende Benzerlik – Yeni Nesil Test</title><style>.soru{{margin:0;padding-bottom:16px}}.soru p{{margin:0 0 4px}}.siklar{{margin-top:4px;gap:3px 0;grid-template-columns:repeat(5,1fr)}}.soru svg{{display:block;margin:6px auto 8px}}.sorular{{height:690px}}body>.serit,body>.bolum,.baslik-kutusu{{margin-right:2px}}</style></head><body>
<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>TYT Geometri<br>Üçgende Benzerlik – Yeni Nesil Test</h1><div class="alt">{ALT}</div></div></div>
<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 50 dk</span></div>
<div class="serit">Bu test <b>30 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. Önce <b>Üçgende Benzerlik Konu Özetini</b> gözden geçirmen önerilir.</div>
<div class="bolum">ÜÇGENDE BENZERLİK <span class="t">(Sorular 1–30)</span></div>
<div class="sorular">{Q}</div></body></html>'''
d=R+'tyt-ucgende-benzerlik-yeni-nesil-test';os.makedirs(d,exist_ok=True);open(d+'/test.html','w',encoding='utf-8').write(T_)
